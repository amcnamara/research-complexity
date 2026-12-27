"""Paired, repeated and two-outside-row tests of stronger intermediate conjectures."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from counts import span
from promotion import splits
from response import spectrum


def count_choices(n, d, size):
    """Select size occurrences from d groups of n, hitting every group."""
    if size < d or size > d*n:
        return 0
    return sum((-1)**i*comb(d, i)*comb((d-i)*n, size) for i in range(d+1))


def scores(n, d, m):
    """Per-normal magnitudes with d repeated axes and two exceptional vectors."""
    def C(i, j):
        return count_choices(n, d-i, m-j)

    a, b, c = C(0, 1), C(1, 2), C(2, 3)
    twice_total = (5*a+6*C(0, 2)+4*d*b+2*C(0, 3)+2*d*C(1, 3)+comb(d, 2)*c)
    return tuple(F(x, twice_total) for x in (a, b, c))


def value(d, coeff, j, sign):
    a, b, c = coeff
    s = d-2*j
    return 1-a*sign-b*(1+sign)*s-c*(s*s-d)/2


def ratios(n, d):
    k = d+1
    f, g = (scores(n, d, m) for m in [k, k+1])
    ratio, pair = F(0), F(0)
    for j in range(d+1):
        for sign in (-1, 1):
            x, y = value(d, f, j, sign), value(d, g, j, sign)
            w = F(comb(d, j), 2**(d+1))
            ratio += w*x/y
            pair += w*x*y
    return f, g, ratio, pair


def compare(n, d):
    high = 1<<d
    xs = tuple(i for j in range(d) for i in [1<<j]*n)+(high, 2*high-1)
    for m, spec in enumerate(spectrum(xs, d+1, 0), d+1):
        a, b, c = scores(n, d, m)
        for u, s in enumerate(spec):
            w = (u % high).bit_count()
            expected = a if u == high else b if w == 1 else c if w == 2 and u < high else 0
            assert s == expected


if __name__ == "__main__":
    q = splits((1, 1, 2, 2, 4, 4), 3, 7, 0)
    assert q[3:5] == [8, 12]
    print("plane proof fails in rank three", q)
    X = (1, 2, 4)*4
    A = [sum(span(s)==3 for s in combinations(X, m)) for m in (3, 4)]
    B = [sum(span(s+(7,))==3 for s in combinations(X, m)) for m in (2, 3)]
    print("full polynomials", A, B, "cross difference", A[0]*B[1]-A[1]*B[0])
    assert A[0]*B[1] < A[1]*B[0]
    for n, d in [(2, 2), (3, 3), (2, 4)]:
        compare(n, d)
    print("three direct spectrum checks passed")
    for n, d in [(6, 4), (2, 8), (17, 4)]:
        f, g, ratio, pair = ratios(n, d)
        assert f[0] < g[0] and pair > 1
        if (n,d) == (17,4):
            assert ratio > 1 and pair == F(48517469,47153341)
        print(n, d, f, g, "reciprocal minus one", ratio-1, float(ratio-1))
