"""Exact small tests of the group restriction and conditional square step."""
from itertools import combinations, product
from fractions import Fraction
from math import comb


def words(n):
    return product((0, 1), repeat=n)


def display(x):
    return list(x)+[a*b for a, b in combinations(x, 2)]


def center(a, x):
    # Linear part on directions. The base constant is 1 minus the apex coordinate.
    r = a[0]
    n = len(x)
    sx = [1-2*t for t in x]
    b = [r]+[sx[i]*a[i+1]-r*x[i] for i in range(n)]
    for k, (i, j) in enumerate(combinations(range(n), 2)):
        b.append(sx[i]*sx[j]*a[1+n+k]+x[j]*sx[i]*a[i+1]
                 + x[i]*sx[j]*a[j+1]-r*x[i]*x[j])
    return b


def rank(rows):
    pivot = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i, x in enumerate(v):
            if not x:
                continue
            if i not in pivot:
                pivot[i] = [y/x for y in v]
                break
            v = [y-x*z for y, z in zip(v, pivot[i])]
    return len(pivot)


def projection():
    # Two copies in each of the two banks, and an unused bit on each side.
    groups = [0, 1, None, 1, 0, 1, 0, 0, None, 1]
    n, m = len(groups), 2
    cols = [1+n+k for k, (i, j) in enumerate(combinations(range(n), 2))
            if i < n//2 <= j]
    hits = checks = 0
    counts = {x: 0 for x in words(n)}
    for mask in words(n):
        base = [tuple(a ^ (t[g] if g is not None else 0)
                      for a, g in zip(mask, groups)) for t in words(m)]
        for x in base:
            counts[x] += 1
            hits += 1
            cross = []
            for y in base:
                v = [-1]+display(y)
                b = center(v, x)
                assert center(b, x) == v
                assert b == [-1]+display([a ^ c for a, c in zip(x, y)])
                cross.append([b[j] for j in cols])
                if x == y:
                    assert not any(cross[-1])
                checks += 1
            assert rank(cross) == m+comb(m, 2)
    assert set(counts.values()) == {2**m}
    return hits, checks


def square():
    # A row in three retained bits, including apex price. Check the
    # quadratic coefficients after centering at each possible word.
    rows = exceptions = 0
    for a in product((-1, 0, 1), repeat=7):
        if not any(a):
            continue
        rows += 1
        bad = []
        c, u, v = a[0], a[1:4], a[4:]
        for x in words(3):
            diag = [c*x[i]+(2*x[i]-1)*u[i] for i in range(3)]
            off = [2*(c*x[i]*x[j]+u[i]*x[j]+u[j]*x[i]-v[k])
                   for k, (i, j) in enumerate(combinations(range(3), 2))]
            vanish = not any(diag+off)
            assert vanish == (list(a[1:]) == [-c*w for w in display(x)])
            if vanish:
                bad.append(x)
        assert len(bad) <= 1
        exceptions += len(bad)
    return rows, exceptions


if __name__ == "__main__":
    assert __debug__
    print("survivals, centered directions", projection())
    print("visible rows, unique exceptions", square())
