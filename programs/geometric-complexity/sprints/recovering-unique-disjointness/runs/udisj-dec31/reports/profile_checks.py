"""Exact checks for the profile interpolation and dimension controls."""
from fractions import Fraction as F
from itertools import product
from math import prod


def interpolate(x, m):
    # The directions are standard coordinates and there is a fixed zero column.
    a = max(map(abs, x))
    choices = []
    for value in x:
        u = value * m / a
        j = u // 1
        frac = u - j
        choices.append([(j, 1 - frac)] + ([(j + 1, frac)] if frac else []))
    shift = F(0)
    combined = [F(0)] * (1 + len(x))
    for term in product(*choices):
        z, w = zip(*term)
        assert max(map(abs, z)) == m
        vertex = [F(0)] + [F(j, m) for j in z]
        mass = a * prod(w)
        shift -= mass * min(vertex)
        for j, value in enumerate(vertex):
            combined[j] += mass * (value - min(vertex))
    v = [F(0), *x]
    c = shift + min(v)
    assert 0 <= c <= a * (len(x) - 1) / m
    assert combined == [value - min(v) + c for value in v]
    return c


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(F, row))
        for j, coeff in enumerate(v):
            if not coeff:
                continue
            if j not in basis:
                basis[j] = [a / coeff for a in v]
                break
            v[:] = [a - coeff * b for a, b in zip(v, basis[j])]
    return len(basis)


def segment(k):
    rows = []
    for a in range(1, 2**k):
        s = [(1 - (a & b).bit_count())**2 for b in range(2**k)]
        assert min(s) == 0 and max(s) <= k**2 and s[0] == 1
        rows.append([value - s[0] for value in s])
    assert rank(rows) == k * (k + 1) // 2


if __name__ == '__main__':
    for r in range(1, 5):
        for m in (1, 2, 3):
            counts = sum(max(map(abs, p)) == m for p in product(range(-m, m+1), repeat=r))
            assert counts == (2*m+1)**r - (2*m-1)**r
        offsets = [interpolate(x, m) for m in (1, 2, 3)
                   for x in product(map(F, range(-3, 4)), repeat=r) if any(x)]
        print(r, len(offsets), 'profiles, positive shifts', sum(c > 0 for c in offsets))
    for k in range(1, 8):
        segment(k)
    print('Segment controls through seven bits passed.')
