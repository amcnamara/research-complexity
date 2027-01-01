"""Finite checks for exposure-bands.md. All calculations are exact."""
from fractions import Fraction as Q
from itertools import combinations, product


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                pivots[j] = [x/v[j] for x in v]
                break
            v = [a-v[j]*b for a, b in zip(v, pivots[j])]
    return len(pivots)


def vec(n, x):
    return [1] + [int(i in x) for i in range(n)] + [
        int(i in x and j in x) for i, j in combinations(range(n), 2)]


def flags():
    counts = [0, 0]
    for k in range(2, 7):
        cube = [set(a) for m in range(k+1) for a in combinations(range(k), m)]
        for x in cube:
            # Evaluation rows of the linear and quadratic pieces of each mismatch test.
            mat = [[int((i in x) != (i in z)) * int(j is None or j in z)
                    for z in cube] for i in range(k) for j in [None, *range(k)] if j != i]
            assert rank(mat) == k*(k+1)//2
            counts[0] += 1
            for z in cube:
                val = sum((1 + sum(4096**(j+1) for j in z if j != i))
                          for i in range(k) if (i in x) != (i in z))
                assert (val == 0) == (x == z)
                counts[1] += 1
    print("flag spans and tightness", counts)


def section():
    # One balanced label, every mark. Permuting positions covers the other labels.
    rows = []
    for r in (2, 3):
        n = 4*r
        rows = [set(u+v) for u in combinations(range(2*r), r)
                for v in combinations(range(2*r, n), r)]
        dim = rank(vec(n, b) for b in rows) - 1
        assert dim == n*(n+1)//2-2*n-1
        print("positions, marks, affine dimension", n, len(rows), dim)


def band(d, b, f):
    return 2*(f(-d/2)-f(-d))/d - (f(-b)-f(-2*b))/b


def sectors():
    # Four terminals for two horizontal forms, with every nonempty sublist retained.
    x = {0, 1, 2, 3}
    rows = [set(u+v) for u in combinations(range(4), 2)
            for v in combinations(range(4, 8), 2)]
    gaps = lambda y: [(len(b & y)-2)**2 for b in rows]
    h = gaps({0, 2, 4, 6})
    t = [(a-b, a-c) for a, b, c in zip(h, gaps({1, 2, 4, 6}), gaps({0, 2, 5, 6}))]
    assert sum(u for u, v in t) == sum(v for u, v in t) == 0
    assert all(len(x & row) == 2 for row in rows)
    signs = list(product([-1, 1], repeat=2))
    probes = [next(p for p in t if all(u*v > 0 for u, v in zip(p, s))) for s in signs]
    checked = 0
    for j, p in enumerate(probes):
        d = Q(32**(j+1))
        b = 4*d
        for i, s in enumerate(signs):
            tests = [32**(i+1)*u*v for u, v in zip(p, s)]
            for mask in (1, 2, 3):
                for zero in (True, False):
                    c = max([tests[l] for l in range(2) if mask >> l & 1]
                            + ([0] if zero else []))
                    assert band(d, b, lambda u: max(-u, c)) == int(i == j)
                    checked += 1
        assert band(d, b, lambda u: 39*u+7) == 0
    print("isolated comparisons", checked)


if __name__ == "__main__":
    flags()
    section()
    sectors()
