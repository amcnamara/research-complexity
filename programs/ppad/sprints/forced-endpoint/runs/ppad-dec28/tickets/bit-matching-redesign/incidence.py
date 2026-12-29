"""Finite incidence and reverse-sampling checks for the separate point family."""
from collections import Counter, defaultdict
from itertools import product, combinations, combinations_with_replacement, permutations
from math import comb, factorial

Q = 3
DIM = 5


def points(d):
    """Use the unique normalized vector on each line."""
    return [(0,)*i + (1,) + w for i in range(d)
            for w in product(range(Q), repeat=d-i-1)]


def spaces(d):
    """Enumerate all reduced row echelon bases and encode their points by bits."""
    labels = {v: i for i, v in enumerate(points(DIM))}
    coeffs = points(d)
    for pivots in combinations(range(DIM), d):
        free = [(i, j) for i, p in enumerate(pivots)
                for j in range(p+1, DIM) if j not in pivots]
        rows = [[int(j == p) for j in range(DIM)] for p in pivots]
        for values in product(range(Q), repeat=len(free)):
            for (i, j), a in zip(free, values):
                rows[i][j] = a
            mask = 0
            for c in coeffs:
                v = tuple(sum(c[i]*rows[i][j] for i in range(d)) % Q for j in range(DIM))
                mask |= 1 << labels[v]
            assert mask.bit_count() == len(coeffs)
            yield mask


def geometry():
    lower, upper = list(spaces(3)), list(spaces(4))
    assert len(lower) == len(set(lower)) == 1210
    assert len(upper) == len(set(upper)) == 121
    assert all(a & b for a, b in combinations_with_replacement(lower, 2))
    p = [1 << i for i in range(len(points(DIM)))]
    below = defaultdict(list)
    for v in lower:
        above = [w for w in upper if w & v == v]
        assert len(above) == Q+1
        for w in above:
            below[w].append(v)
        assert all(sum(bool(w & bit) for w in above) == 1 for bit in p if not bit & v)
    for w in upper:
        subs = below[w]
        assert len(subs) == 40
        for bit in p:
            assert sum(bool(v & bit) for v in subs) == (13 if w & bit else 0)
    print("three-spaces, four-spaces, flags", len(lower), len(upper),
          sum(map(len, below.values())))


def reverse():
    # A small separate core with three names per colour and an extra blue plus.
    # Keep the deletion size two, vary the number of eligible edges.
    cols = (0, 0, 0, 1, 1, 1, 0)
    hist = {}
    for colour in (0, 1):
        by_upper = defaultdict(Counter)
        for row in permutations(range(7)):
            hole = row[-1]
            if cols[hole] != colour:
                continue
            eligible = [i for i, x in enumerate(row[:-1]) if cols[i] == cols[x] == colour]
            n = len(eligible)
            for deleted in combinations(eligible, 2):
                upper = tuple(x if i not in deleted else -1 for i, x in enumerate(row[:-1]))
                by_upper[upper][hole, n] += 1
        for upper, counts in by_upper.items():
            holes = set(range(7)) - set(upper)
            n = 2 + sum(x >= 0 and cols[i] == cols[x] == colour for i, x in enumerate(upper))
            assert len(holes) == 3 and all(cols[x] == colour for x in holes)
            assert counts == Counter({(x, n): factorial(2) for x in holes})
            assert comb(n, 2) > 0  # the same deletion denominator for each lower preimage
        hist[colour] = len(by_upper)
    print("upper cores by colour", hist[0], hist[1])


if __name__ == "__main__":
    geometry()
    reverse()
