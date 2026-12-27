"""Gate-level replay on a complete one-row slice of K5.

Each wire is a Python integer, one bit per input on the slice. Every monitored
hash copy operates on the same input vectors. Binary gate costs are charged
before evaluation even when the vector is constant on this slice.
"""

from functools import reduce
from itertools import combinations
from operator import and_, or_


V = range(5)
EDGES = list(combinations(V, 2))
INC = [[e for e in EDGES if w in e] for w in V]
ARCS = [(w, INC[w].index(e), u, INC[u].index(e)) for e in EDGES
        for w, u in [e, e[::-1]]]
LABELS = range(2, 32)  # code = 2 * nonzero mask + right side
BITS = range(5)
COUNT = 1 << 16
ALL = (1 << COUNT) - 1
EVEN = sum(1 << t for t in range(16) if t.bit_count() % 2 == 0)


def truth_column(t):
    # The t-th input port toggles after every 2^t consecutive examples.
    block = 1 << (1 << t)
    return ALL // (block + 1) * block


def input_table():
    return [[truth_column(t) for t in range(16)]] + [
        [ALL if EVEN >> t & 1 else 0 for t in range(16)] for _ in range(4)]


class Gates:
    def __init__(self):
        self.binary = 0
        self.unary = 0

    def both(self, x, y):
        self.binary += 1
        return x & y

    def either(self, x, y):
        self.binary += 1
        return x | y

    def invert(self, x):
        self.unary += 1
        return ALL ^ x

    def conjunction(self, xs):
        values = list(xs)
        self.binary += max(0, len(values) - 1)
        return reduce(and_, values) if values else ALL

    def disjunction(self, xs):
        values = list(xs)
        self.binary += max(0, len(values) - 1)
        return reduce(or_, values) if values else 0


def removal(g, rows):
    return [{j: g.disjunction(row[t] for t in range(16)
                              if ((j >> 1) & t).bit_count() % 2 != j & 1)
             for j in LABELS} for row in rows]


def independent(tuples):
    span = {0}
    for t in tuples[1:]:
        span |= {a ^ t ^ tuples[0] for a in span}
    return len(span) == 1 << (len(tuples) - 1)


def guard(g, rows, k):
    nonempty = g.conjunction(g.disjunction(row) for row in rows)
    flags = [g.disjunction(g.conjunction(row[t] for t in group)
                           for group in combinations(range(16), d + 1) if independent(group))
             for row in rows for d in (1, 2, 3)]
    thresholds = [ALL] + [0] * (len(flags) - k)
    for x in flags:
        thresholds = [ALL] + [g.either(old, g.both(x, lower))
                              for lower, old in zip(thresholds, thresholds[1:])]
    return nonempty, thresholds[-1]


def rail(w, i, b):
    # Index 0 is occupancy. State bits start at 1.
    return 1 + 10 * w + 2 * i + b


WIDTH = 1 + 10 * len(V)


def copy(g, m, anchor, buckets):
    # Dualize the simulation at every gate, including code rails, final test
    # and incoming merges. A logical true in H is physical zero in its dual.
    meet, join = g.either, g.both
    every, some = g.disjunction, g.conjunction
    yes, no = 0, ALL
    cells = [[no] * WIDTH for _ in range(buckets)]
    cells[0][0] = yes
    for w in V:
        for i in BITS:
            cells[0][rail(w, i, 0)] = yes

    for step in V:
        target = [[no] * WIDTH for _ in range(buckets)]
        for h, state in enumerate(cells):
            picks = [[no] * 4 for _ in V]
            if step == 0:
                w = anchor[0]
                picks[w][INC[w].index(anchor)] = yes
                pad = no
            else:
                blank = [every(state[rail(w, i, 0)] for i in range(1, 5)) for w in V]
                written = [some(state[rail(w, i, 1)] for i in range(1, 5)) for w in V]
                pad = yes
                for w, i, u, j in ARCS:
                    force = meet(state[rail(w, i + 1, 1)], blank[u])
                    skip = join(state[rail(w, i + 1, 0)], written[u])
                    picks[u][j] = meet(pad, force)
                    pad = meet(pad, skip)
            at = [some(row) for row in picks]
            away = [some([pad] + [at[u] for u in V if w != u]) for w in V]
            old = [no] + [meet(away[w], state[rail(w, i, b)])
                          for w in V for i in BITS for b in (0, 1)]
            for a in (0, *LABELS):
                if a == 0:
                    enable = pad
                else:
                    enable = some(meet(m[w][a], some(picks[w][i] for i in range(4)
                                                       if a >> (i + 1) & 1)) for w in V)
                send = meet(state[0], enable)
                # A fixed permutation of bucket indices, no gate on the data.
                dest = target[h ^ (a if buckets == 32 else 0)]
                dest[0] = join(dest[0], send)
                for w in V:
                    for i in BITS:
                        for b in (0, 1):
                            idx = rail(w, i, b)
                            updated = state[idx] if not a else (
                                join(old[idx], at[w]) if (a >> i) & 1 == b else old[idx])
                            dest[idx] = join(dest[idx], meet(send, updated))
        cells = target

    accepted = []
    for state in cells:
        ok = state[0]
        for w, i, u, j in ARCS[::2]:
            eq = some(meet(state[rail(w, i + 1, b)], state[rail(u, j + 1, b)])
                      for b in (0, 1))
            ok = meet(ok, eq)
        even, odd = yes, no
        for w in V:
            x, y = state[rail(w, 0, 0)], state[rail(w, 0, 1)]
            even, odd = (join(meet(even, x), meet(odd, y)),
                         join(meet(even, y), meet(odd, x)))
        accepted.append(meet(ok, odd))
    return some(accepted)


def replay():
    inputs = input_table()
    g = Gates()
    m = removal(g, inputs)
    # Each result below is already dualized. The outer AND of simulations
    # becomes OR, and the OR over starting edges becomes AND.
    pairs = [(copy(g, m, edge, 1), copy(g, m, edge, 32)) for edge in EDGES]
    absent = g.conjunction(g.either(a, b) for a, b in pairs)
    common = g.binary
    assert not g.unary
    bad = reduce(and_, [a for a, _ in pairs])
    good = reduce(and_, [b for _, b in pairs])
    positive = reduce(or_, (inputs[0][t] for t in range(16) if EVEN >> t & 1))
    assert good == absent == positive
    lost = (positive & ~bad).bit_count()
    assert lost > 0
    print("positives lost with only the colliding copy", lost)
    print("common physical binary gates", common)
    for b in range(8):
        g = Gates()
        k = 3 * b // 7
        n, q = guard(g, inputs, k)
        output = g.both(n, g.either(g.invert(q), absent))
        assert g.unary == 1
        # If row zero has an even tuple, that tuple extends by connectedness
        # of the other four vertices. Otherwise the odd half covers the row.
        neg = sum(1 << row for row in range(1, 65536)
                  if not row & EVEN and 8 - row.bit_count() <= b)
        assert output & positive == positive and not output & neg and not output & 1
        assert output & q == positive & q
        assert (neg & q) == neg
        print("b, positives, required nonempty negatives, gates, NOTs",
              b, positive.bit_count(), neg.bit_count(), common + g.binary + g.unary, g.unary)


if __name__ == "__main__":
    replay()
