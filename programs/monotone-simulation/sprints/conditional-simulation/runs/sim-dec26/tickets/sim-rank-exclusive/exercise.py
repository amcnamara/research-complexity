"""Full profiles, exchange conditions, labelled scores and the promise masks."""
from bisect import bisect_left
from collections import Counter
from itertools import product
from math import comb
from random import Random

from fixture import Graph, bits, members, add, erase


B = 3
T = 2


class Data:
    def __init__(self, g):
        self.rows = g.rows.copy()
        self.deg = list(map(g.deg, range(len(self.rows))))

    def __call__(self, a, b):
        A, B = self.rows[a] & ~(1 << b), self.rows[b] & ~(1 << a)

        def degrees(mask):
            return tuple(sorted(self.deg[i] for i in members(mask)))
        # The implicit s universal vertices occur in every common list.
        return self.rows[a] >> b & 1, degrees(A & B), degrees(A & ~B), degrees(B & ~A)


def dominates(new, old):
    assert new[0] == old[0]
    for u, v in zip(new[1:], old[1:]):
        assert len(u) >= len(v)
        assert all(i >= j for i, j in zip(reversed(u), reversed(v)))


def reference(g, bit):
    D, d, r, m = g.D(), g.d, g.r, B*g.j
    common = ((g.rem_degree,)*(22*d) + (D,)*(4*d+4*r-12*m)
              + (D+4,)*(6*m) + (D+5,)*(6*m))
    exclusive = (D,)*(3*d-bit+r-6*m) + (D+4,)*(3*m) + (D+5,)*(3*m)
    return bit, common, exclusive, exclusive


class Tests:
    def __init__(self, g):
        self.g = g
        self.U, self.V = reference(g, 1), reference(g, 0)
        self.guard = frozenset((g.A[0][g.r], g.A[1][g.r]))

    def value(self, k, a, b, data):
        x, C, L, R = data
        if k == 2:
            return x * (frozenset((a, b)) == self.guard)
        g = self.g
        i, j = g.labels[a], g.labels[b]
        if j < i:
            i, j, L, R = j, i, R, L
        c = g.s + len(C)
        di, dj = c + x + len(L), c + x + len(R)

        def count(A, t):
            return len(A)-bisect_left(A, t)

        def full(A, t, opposite):
            return g.s + count(C, t) + count(A, t) + x*(opposite >= t)

        w = (13*i + 41*j + 7*i*j) % 127
        cuts = [g.D(), g.D()+1, g.D()+4, g.D()+5]
        h, p, q = cuts[w % 4], cuts[i % 4], cuts[j % 4]
        union = c + len(L) + len(R)
        if k == 0:
            # Three different cutoffs, asymmetric realisation by label.
            return (x*w + (1+i % 7)*full(L, p, dj) + (1+j % 3)*full(R, q, di)
                    + 2*(g.s+count(C, h)) + (w % 5)*(di-x))
        # One common cutoff. Include the external union, which favors V.
        return (x*(1+w % 13) + (w % 8)*union + full(L, h, dj) + full(R, h, di)
                + count(C, h))

    def gap(self, k, pair):
        return self.value(k, *pair, self.U)-self.value(k, *pair, self.V)


def select(g, old, tests, rng, counts):
    for p, q in product(g.central(0), g.central(1)):
        assert old(g.A[0][p], g.A[1][q]) == tests.U
        counts["main references"] += 1
    for p in g.central(2):
        assert old(*g.pair(p)) == tests.V
        counts["outside references"] += 1
    candidates = list(product(g.central(0), g.central(1)))
    rng.shuffle(candidates)
    for p, q in candidates:
        e = g.A[0][p], g.A[1][q]
        match = []
        for k in range(B):
            z = max((t for t in g.central(2) if t not in match),
                    key=lambda t: tests.gap(k, g.pair(t)))
            if max(0, tests.gap(k, g.pair(z))) < max(0, tests.gap(k, e)):
                break
            match.append(z)
        else:
            choices = [[t] + rng.sample([x for x in g.central(i) if x != t], B-1)
                       for i, t in enumerate((p, q))]
            return e, choices+[match]
    raise AssertionError((g.d, g.r, g.j))


def verify_switches(g, old, new, e, choices, counts):
    def adjacent(i, j):
        return (new.rows[i] >> j) & 1

    def switch(pair):
        a, b = pair
        assert len(set((*pair, *e))) == 4 and not adjacent(a, b)
        rows = new.rows.copy()
        add(rows, *e)
        for i, t in zip(e, pair):
            erase(rows, i, t)
        add(rows, a, b)
        for i in (*pair, *e):
            assert not old.rows[i] & ~rows[i]
            assert rows[i].bit_count() == new.deg[i]-g.s
        counts["exchanges"] += 1

    for i, row in enumerate(old.rows):
        assert row & ~new.rows[i] == (1 << e[1-e.index(i)] if i in e else 0)
        assert old.deg[i] <= new.deg[i]
    A, B = [g.new(i, choices[i][0]) for i in (0, 1)]
    for pair in product(A[2:], B[2:]):
        switch(pair)
    # Three cyclic options per side avoid any two observed labels.
    for pair in zip(A[:2], B[:2]):
        switch(pair)
        assert all(new.deg[t] == g.D()+4 for t in [*pair, *e])
    for i, side in enumerate((A, B)):
        # Universal vertices see both replacements and neither is universal.
        counts["incident"] += g.s
        for z in range(len(g.rows)):
            if z in e:
                continue
            assert any(z not in (A[t], B[t]) and adjacent(z, side[t]) == adjacent(z, e[1-i])
                       for t in (0, 1))
            counts["incident"] += 1


def masks(g, truth, rows=None):
    # Evaluate the circuit on actual full rows, including the universal bits.
    if rows is None:
        full = (1 << g.v)-1
        n = len(g.rows)
        pad = full ^ ((1 << n)-1)
        rows = [row | pad for row in g.rows] + [full ^ (1 << z) for z in range(n, g.v)]
    deg = list(map(int.bit_count, rows))
    U = bits(i for i, x in enumerate(deg) if x >= g.v-1)
    high = bits(i for i, x in enumerate(deg) if x >= g.s+28*g.d)
    J = bits(i for i, x in enumerate(deg) if x >= g.s+28*g.d-2
             and (high & ~(1 << i)).bit_count() >= g.s+58*g.d-1)
    A = bits(i for i in members(J) if rows[i] & J)
    Q = bits(i for i, row in enumerate(rows) if (U & ~(1 << i)).bit_count() >= g.s
             and (A & row).bit_count() >= 22*g.d-2)
    answer = sum((rows[i] & Q).bit_count() for i in members(Q)) >= 2*comb(g.H, 2)
    if truth is None:
        assert not answer and Q == 0
    else:
        assert J == bits(sum(g.rem, [])+g.static) and A == bits(sum(g.rem, []))
        assert Q == bits(g.C) and answer == truth


def run(v, seed, partial, counts):
    g = Graph(v, seed)
    rng = Random(seed+1)
    while g.r <= g.d//3:
        for j in range(T):
            old = Data(g)
            tests = Tests(g)
            masks(g, True)
            counts["promise"] += 1
            e, choices = select(g, old, tests, rng, counts)
            if partial and (T*g.r+j) % 3 != 0:
                g.step([rng.sample(g.central(i), B) for i in range(3)])
                counts["omissions" if j else "overshoots"] += 1
                continue
            g.step(choices)
            erase(g.rows, *e)
            assert g.weight() == g.start + (j+1)*263*B-1
            new = Data(g)
            masks(g, False)
            counts["promise"] += 1
            dominates(new(*e), tests.V)
            verify_switches(g, old, new, e, choices, counts)
            for k, p in enumerate(choices[2]):
                z = g.pair(p)
                dominates(new(*z), tests.U)

                def gain(pair):
                    return (tests.value(k, *pair, new(*pair))
                            - tests.value(k, *pair, old(*pair)))
                gap = tests.gap(k, e)
                assert gain(z) >= max(0, gap) >= -gain(e)
                counts["positive"] += gap > 0
                counts["negative"] += gap < 0
            assert tests.value(2, *tests.guard, new(*tests.guard))
            add(g.rows, *e)
            counts["responses"] += 1
        g.finish_block()
        for pair in [rng.sample(g.C, 2), rng.sample(sum(g.rem, []), 2)]:
            erase(g.rows, *pair)
            masks(g, False)
            counts["promise"] += 1
            add(g.rows, *pair)
    isolated = [0]*v
    clique = bits(rng.sample(range(v), g.h))
    for z in members(clique):
        isolated[z] = clique ^ (1 << z)
    masks(g, None, isolated)
    counts["isolated failures"] += 1


if __name__ == "__main__":
    counts = Counter()
    for v in (512*32, 512*33+1):
        for partial in (False, True):
            run(v, 1007+v+int(partial), partial, counts)
            print(v, partial, dict(sorted(counts.items())), flush=True)
