"""Exact rank sandwiches and incidence checks for active banks."""

from itertools import combinations, product
from random import Random


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def check(b, q):
    # The membership vectors are computed from the literal definition.
    order = list(product(range(2), range(b)))
    positive = {}
    for i, pair in enumerate(order):
        start = 2 + (2*q+1)*i
        positive[pair] = [start] + [start+1+2*j for j in range(q)]
    base = 2 + (2*q+1)*len(order)
    n = base + 4
    pairs = {e: i+n+1 for i, e in enumerate(combinations(range(n), 2))}

    def vector(x):
        indices = [j for j in range(n) if x >> j & 1]
        return 1 + 2*x + sum(1 << pairs[e] for e in combinations(indices, 2))

    def word(i, j, x, y):
        labels = {0, 1}
        for side, (bank, state) in enumerate([(i, x), (j, y)]):
            whole, *pos = positive[side, bank]
            labels.add(whole)
            for bit, loc in enumerate(pos):
                labels.add(loc + (1 - (state >> bit & 1)))
            # Two unions per side, the second allows the empty part.
            if pos[bank % q] in labels:
                labels.add(base+side*2)
            if bank % 2 == 0:
                labels.add(base+side*2+1)
        return sum(1 << p for p in labels)

    grid = list(product(range(b), repeat=2))
    words = [word(i, j, x, y) for i, j in grid
             for x, y in product(range(1 << q), repeat=2)]
    rows = [sum(1 << i for i in s)
            for k in range(b+3) for s in combinations(range(n), k)]

    def tight(family):
        return {a for a in rows if all(1 <= (a & w).bit_count() <= 2 for w in family)}

    def sandwich(family, target):
        masks = tight(family)
        # Over the integers each loss vanishes on every such mask.
        lo = rank(vector(x) for x in family)
        hi = 1+n+len(pairs) - rank(vector(x) for x in masks)
        assert lo == hi == target, (lo, hi, target)
        return masks

    whole = sandwich(words, b*b*(q+1)**2 + b*q*(q-1))
    pool = []
    counts = []
    for i, j in grid:
        restricted = [word(i, j, x, x) for x in range(1 << q)]
        small = sandwich(restricted, 1 + q + q*(q-1)//2)
        assert whole <= small
        counts.append(len(small))
        for w in restricted:
            off = 0
            for k, l in grid:
                for a in positive[0, k]:
                    for c in positive[1, l]:
                        bit = (w >> a & 1) * (w >> c & 1)
                        if (i, j) != (k, l):
                            assert bit == 0
                        off = 2*off + bit
            pool.append(off)
    expected = b*b*(1 + q + q*(q-1)//2)
    assert rank(pool) == expected
    print("labels, words, tight rows, restricted rows, pooled rank",
          n, len(words), len(whole), counts, expected)


def rectangular():
    rng = Random(41)
    q, t = 44, 3
    # Last-pair pivots plus earlier terms. Full binary rank certifies
    # that no nonzero real matrix can pass in the selected fixtures.
    ranks = []
    for _ in range(12):
        l, r = [[rng.randrange(t+2) for _ in range(q)] for _ in range(2)]

        def entry(e):
            i, j = divmod(e, q)
            if not l[i] or not r[j]:
                return 0
            return 1 << ((l[i]-1)*(t+1) + r[j]-1)

        rows = []
        for e in rng.sample(range(1, q*q), q*q//2):
            row = entry(e)
            for _ in range(4):
                row ^= entry(rng.randrange(e))
            rows.append(row)
        ranks.append(rank(rows))
    assert min(ranks) == (t+1)**2
    print("rectangular pivot equations, ranks", len(ranks)*len(rows), ranks)


def detection():
    q = 4
    tests = 0
    for v in product(range(-1, 2), repeat=q+1):
        if not any(v):
            continue
        for offset in range(-3, 4):
            hits = sum(offset + coin*a != 0 for coin in (0, 1) for a in v)
            assert hits >= 1
            tests += 1
    print("shifted single-bank tests", tests)


def split():
    # A hub, an additional row with three incidences, and singleton rows.
    # All original variables have one or two occurrences.
    rows = [[(i, (-1)**i * (i+1)) for i in range(7)],
            [(1, 2), (3, -7), (4, 5)], [(5, 1)], [(6, 3)]]
    rhs = [6, 0, 1, 3]
    new = []
    prev = []
    internal = 7
    for row, b in zip(rows, rhs):
        last = None
        for j, pair in enumerate(row):
            parts = [pair]
            if last is not None:
                parts.append((last, 1))
            if j+1 < len(row):
                last = internal
                internal += 1
                prev.append(list(parts))
                parts.append((last, -1))
            new.append((parts, b if j+1 == len(row) else 0))
    assert internal <= 3*7
    neighbors = [set() for _ in range(internal)]
    for parts, _ in new:
        for j, _ in parts:
            neighbors[j].update(k for k, _ in parts if k != j)
    assert max(map(len, neighbors)) <= 4
    count = 0
    for vals in product(range(-1, 2), repeat=7):
        x = list(vals)

        def val(row):
            return sum(c*x[i] for i, c in row)

        for partial in prev:
            x.append(val(partial))
        assert [val(row)-b for row, b in new if val(row) != b] == [
            val(row)-b for row, b in zip(rows, rhs) if val(row) != b]
        count += 1
    print("split variables, maximal degree, residual tests",
          internal, max(map(len, neighbors)), count)


if __name__ == "__main__":
    check(2, 1)
    check(2, 2)
    rectangular()
    detection()
    split()
