"""Rational signed identities on a whole cube, including all diagonal ties.

The Fourier ranks remove every degree-d polynomial on the even fiber.
For length n <= 7 the exact tables are small enough to test all ordered pairs.
"""

from fractions import Fraction
from itertools import product
from math import prod


def label(x, a):
    return sum(t for j, t in enumerate(a) if x >> j & 1)


def weights(x, a, i, delta):
    return prod((Fraction(delta+t, delta-t) for j, t in enumerate(a)
                 if j != i and x >> j & 1), start=Fraction(1))


def row(x, a):
    f = label(x, a)
    reading = {}
    for i, alpha in enumerate(a):
        side = x >> i & 1
        delta = (2*side-1)*alpha
        p = weights(x, a, i, delta)
        reading[i, side] = ((delta-f)*p, p)
    reading[len(a), x.bit_count() % 2] = (-f, 1)
    return reading


def column(y, a):
    f = label(y, a)
    reading = {}
    for i, alpha in enumerate(a):
        side = 1-(y >> i & 1)
        delta = (2*side-1)*alpha
        p = weights(y, a, i, delta)
        reading[i, side] = (1/p, (f+delta)/p)
    reading[len(a), 1-y.bit_count() % 2] = (-1, -f)
    return reading


def rank(rows):
    basis = {}
    for vec in rows:
        v = list(map(Fraction, vec))
        for j, u in basis.items():
            if v[j]:
                v = [x-v[j]*y for x, y in zip(v, u)]
        if any(v):
            j = next(i for i, x in enumerate(v) if x)
            basis[j] = [x/v[j] for x in v]
    return len(basis)


def quotients(n, data):
    even = [x for x in data if x.bit_count() % 2 == 0]
    keys = [(i, 1) for i in range(n)]
    # For row functions use the slots active at column zero. For column
    # functions use the reverse orientation active at row zero.
    ranks = []
    for d in range(1, n//2+1):
        high = [s for s in data if d < s.bit_count() < n-d]
        # Complementary characters restrict to the same function.
        high = [s for s in high if not (s & 1)]
        rows = [[sum((-1)**((x & s).bit_count()) * data[x].get(key, (0, 0))[k]
                     for x in even) for s in high for k in (0, 1)] for key in keys]
        r = rank(rows)
        assert r >= n-(2*d+1)
        assert (r == 0) == (d == n//2)
        ranks.append(r)
    return ranks


def check(a):
    n = len(a)
    vals = range(1 << n)
    rows = {x: row(x, a) for x in vals}
    cols = {x: column(x, a) for x in vals}
    for x, y in product(vals, repeat=2):
        r, c = rows[x], cols[y]
        common = r.keys() & c.keys()
        z = label(x, a)-label(y, a)
        for i, j in product(range(2), repeat=2):
            assert sum(c[s][i]*r[s][j] for s in common) == (z if i == j else 0)
        assert len(common) == (x ^ y).bit_count() + (x ^ y).bit_count() % 2
    back = {x: {(i, 1-o): v for (i, o), v in table.items()} for x, table in cols.items()}
    print(n, len(vals)**2, 'pairs, ranks by increasing degree', quotients(n, rows), quotients(n, back))


if __name__ == '__main__':
    for n in range(4, 8):
        check([2**i for i in range(n)])
    check([7, -3, 1, 13, -4, 2])
