"""Exact finite probes for two weighted classes. Run with Python 3.13."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random


def det(mat):
    if not mat:
        return F(1)
    return sum((-1)**j * a * det([row[:j]+row[j+1:] for row in mat[1:]])
               for j, a in enumerate(mat[0]) if a)


def det_test():
    rng = Random(2110)
    cases = singular = mixed = 0
    for d, r, rows in product((2, 3, 4), (4, 13, 2**85), (1, 2, 6)):
        for _ in range(3):
            z = [[rng.randrange(-7, 8) for _ in range(d)] for _ in range(rows)]
            b = [[F(sum(x[i]*x[j] for x in z), rows) for j in range(d)] for i in range(d)]
            t = F(1, r)
            def poly(a, h):
                return det([[a*x + h*(i == j) for j, x in enumerate(row)]
                            for i, row in enumerate(b)])
            for u, v in product((1, 3, 2**200), repeat=2):
                a = [u if i%2 == 0 else v for i in range(d)]
                def rowdet(c):
                    return det([[c*x*a[i]*a[j] + (i == j)
                                 for j, x in enumerate(row)] for i, row in enumerate(b)])
                # det((I+C)^-1+tI) = (1+t)^d det(I+tC/(1+t))/det(I+C)
                lhs = poly(1, t)*(1+t)**d*rowdet(t/(1+t))/rowdet(F(1))
                tr = sum(b[i][i] for i in range(d))
                assert lhs*prod(min(x*x, r) for x in a) <= (3*(1+tr/d))**d
                cases += 1
                singular += poly(1, 0) == 0
                mixed += (u*u > r >= v*v or v*v > r >= u*u) and b[0][1] != 0
    print("determinants, singular, mixed with off-diagonal", cases, singular, mixed)


def convolve(x, y):
    out = Counter()
    for (a, i), (b, j) in product(x.items(), y.items()):
        out[a+b] += i*j
    return out


def table(r, count, weight):
    base = Counter()
    for i, j in product(range(r+1), repeat=2):
        base[weight*(2*i-r)*(2*j-r)] += comb(r, i)*comb(r, j)
    totals = Counter({0: 1})
    for _ in range(count):
        totals = convolve(totals, base)
    assert totals.total() == 2**(2*r*count)
    return totals


def lattice():
    checks = ties = 0
    for r, m, k, a, b in product((2, 3, 4), (2, 4), (2, 4), (1, 17), (1, 3)):
        full = convolve(table(r, m, a), table(r, k, b))
        half = convolve(table(r, m//2, a), table(r, k//2, b))
        assert full == convolve(half, half)
        assert full[0] > 0
        for w in (1, 4, 18, 24):
            inside = sum(c for x, c in full.items() if abs(x) <= w)
            assert inside > 0
            ties += bool(full[w])
            # Given first half, the indicator can change only in the two
            # translated intervals of the claimed width.
            for x, e in product((-9, 0, 3, 8), (-2, 0, 1)):
                shifted = sum(c for y, c in half.items()
                              if (abs(x+y+e) <= w) != (abs(x+y) <= w))
                budget = sum(c for y, c in half.items() if abs(abs(x+y)-w) <= abs(e))
                assert shifted <= budget
                checks += 1
    print("interval tests, endpoint hits", checks, ties)


def equal_energy():
    runs = 0
    for k in range(2, 65):
        m = 2*k**4
        r = m*m
        e = 4*k + F(1, k*k)
        a, b = ((e-j)/(m-j) for j in (2*k, 4*k))
        assert 0 < b < a < 1
        assert 2*k+(m-2*k)*a == 4*k+(m-4*k)*b == e
        assert 1 < (m-2*k)*a < r and (m-4*k)*b == F(1, k*k)
        runs += 1
    print("matched stable ranks", runs)


if __name__ == "__main__":
    det_test()
    lattice()
    equal_energy()
