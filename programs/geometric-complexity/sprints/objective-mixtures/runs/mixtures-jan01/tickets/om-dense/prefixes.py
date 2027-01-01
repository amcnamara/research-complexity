"""Exact structural checks for prefixes.md, using the direct one-or-two-hit loss."""
from itertools import product
from math import comb

from signs import reduced
from slices import rank_mod


def probes(m, k):
    """One selector of a general array. All other selectors are fixed at zero."""
    labels = range(m+k)
    items = range(m)
    selector = m
    gaps = range(1, k)
    # Positions for gap l begin at m+1. Pin and spare pair are off every mask.
    masks = [(j, ell) for j in items for ell in gaps]
    products = [{j, a} for j in items for a in labels if a >= selector]
    tight = changes = tests = 0
    for pattern in product(range(1, k+1), repeat=m):
        defining = [{j, m+ell} | ({selector} if ell < pattern[j] else set())
                    for j, ell in masks]
        for bucket in range(1, k+1):
            free = [j for j in items if pattern[j] == bucket]
            fixed = {j for j in items if pattern[j] < bucket}
            for active in (0, 1):
                on = {selector} if active else set()
                on.update(m+ell for ell in gaps if ell >= bucket or not active)
                for x in product((0, 1), repeat=len(free)):
                    word = on | fixed | {j for j, b in zip(free, x) if b}
                    assert all(1 <= len(a & word) <= 2 for a in defining)
                    tight += len(defining)
            for j in free:
                change = [0] * len(products)
                for x, y in product((0, 1), repeat=2):
                    word = fixed | ({j} if x else set()) | ({selector} if y else set())
                    word.update(m+ell for ell in gaps if ell >= bucket or not y)
                    for pos, a in enumerate(products):
                        hits = len(word & a)
                        change[pos] += (-1)**(x+y) * ((hits-1)*(hits-2)//2)
                expected = [int(j in a) * (int(selector in a)
                            - sum(int(m+l in a) for l in gaps if l < bucket))
                            for a in products]
                assert change == expected
                changes += 1
                tests += len(products)
    return tight, changes, tests


def errors(m, k):
    """Gap-prefix subtraction on full and deliberately deficient column lists."""
    n = m*(k-1)
    full = [tuple(int(i == j) for i in range(n)) for j in range(n)]
    # A dense change of basis, I+11^T, is nonsingular over Q.
    dense = [tuple(x+1 for x in v) for v in full]
    assert rank_mod(dense) == n
    pairs = checked = 0
    for x, y in product(product(range(1, k+1), repeat=m), repeat=2):
        differences = []
        for j, (s, t) in enumerate(zip(x, y)):
            v = [int(i == j) * (int(ell < s) - int(ell < t))
                 for i in range(m) for ell in range(1, k)]
            differences.append(v)
        distance = sum(s != t for s, t in zip(x, y))
        assert rank_mod(differences) == distance
        pairs += 1
        for p in (full, dense):
            for drop in (0, 1, 2):
                left = p[drop:]
                projections = [[sum(a*b for a, b in zip(row, v)) for row in left]
                               for v in differences]
                assert rank_mod(projections) + drop >= distance
                checked += 1
    return pairs, checked


def bases():
    """One fixed hidden basis can correct every row in its span."""
    fixtures = [((1, 0), (0, 1), (1, 1), (2, -2)),
                ((2, 3), (1, 1), (-1, -2), (0, 0)),
                ((1, 1), (-1, 1), (3, -1), (4, 4), (0, 0))]
    checked = 0
    for rows in fixtures:
        x, y = rows[:2]
        det = x[0]*y[1] - x[1]*y[0]
        assert det
        for a, b in rows[2:]:
            u, v = a*y[1] - b*y[0], b*x[0] - a*x[1]
            assert tuple(u*i + v*j for i, j in zip(x, y)) == (a*det, b*det)
        for coeffs in product(range(-2, 3), repeat=len(rows)-2):
            r = tuple(sum(c*row[i] for row, c in zip(rows[2:], coeffs)) for i in (0, 1))
            alpha = r[0]*y[1]-r[1]*y[0]
            beta = r[1]*x[0]-r[0]*x[1]
            functional = [-alpha, -beta] + [det*t for t in coeffs]
            assert all(sum(c*u[i] for c, u in zip(functional, rows)) == 0 for i in (0, 1))
            assert len(reduced(rows)) == 2
            checked += 1
    return checked


if __name__ == "__main__":
    trials = [(3, 2), (4, 3), (3, 4), (4, 4)]
    print("tight tests, prefix changes, entries",
          *map(sum, zip(*(probes(*args) for args in trials))))
    print("pairs, column projections",
          *map(sum, zip(*(errors(*args) for args in trials[:-1]))))
    print("signed corrections", bases())
    count = 0
    for m in (16, 32, 64, 128, 256):
        for k in range(2, m+1):
            ball = sum(comb(m, j)*(k-1)**j for j in range(m//16+1))
            assert ball**4 <= k**(3*m)
            count += 1
    print("ball bounds", count)
