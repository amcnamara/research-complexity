"""Rational controls for coherent duration bands."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial


def bump_moment(k, r):
    return sum(F(comb(k, j)*factorial(j+r)*factorial(r), factorial(j+2*r+1))
               for j in range(k+1))


def test_moments(d, r):
    # Use finite vanishing jets for these algebra tests only.
    M = [bump_moment(k, r) for k in range(2*d+1)]
    matrix = [[M[i+j] for j in range(d+1)]+[F(i == 1)] for i in range(d+1)]
    for i in range(d+1):
        row = [x/matrix[i][i] for x in matrix[i]]
        for j in range(d+1):
            if j != i:
                matrix[j] = [x-matrix[j][i]*y for x, y in zip(matrix[j], row)]
        matrix[i] = row
    coeff = [row[-1] for row in matrix]
    lam = 1 / (2*sum(abs(x)*2**j for j, x in enumerate(coeff)))
    signed = [lam*sum(c*M[k+j] for j, c in enumerate(coeff)) for k in range(d+1)]
    assert signed == [0, lam]+[0]*(d-1) and lam > 0
    m = 12
    for sign in (-1, 1):
        for k, moment in enumerate(signed):
            def pair(sigma):
                return sum(N*(F(2**(k+1)-1, k+1)+sgn*moment)/((3*m*N)**k)
                           for N, sgn in [(2**33, sigma), (2**35, -sigma)])
            assert pair(sign) == pair(-sign)
            if k == 1:
                assert pair(sign) == F(1, m)
        # Leading log weights in base two for these dyadic block sizes.
        def lead(sigma):
            return sum((F(3, 2)+sgn*lam)*e/(3*m)
                       for e, sgn in [(33, sigma), (35, -sigma)])
        assert lead(-sign)-lead(sign) == 2*sign*lam*2/(3*m)
    return 2*(d+1)


def test_tail(tmax):
    # Compute the exact absolute coefficient tail at radius 2s and compare to
    # the radius-4s bound. At time t=s^(-3/4), the phase scale is t^(1/3).
    a, b = [0], [0, 1]
    tests = 0
    for t in range(2, tmax+1):
        c = [2*x-y-4*z+2*int(i == 1)
             for i, (x, y, z) in enumerate(zip(b+[0], a+[0, 0], [0]+b))]
        a, b = b, c
        if t in [8, 27, 64, 125, 216]:
            k = round(t**(1/3))
            assert k**3 == t
            s = F(1, k**4)
            big = sum(abs(x)*(4*s)**j for j, x in enumerate(c))
            assert big <= 3**(4*k)  # crude exponential envelope
            for D in (k, 2*k, 4*k, k*k):
                tail = sum(abs(x)*(2*s)**j for j, x in enumerate(c) if j > D)
                assert tail*2**D <= big
                tests += 1
    return tests


def visits():
    tests = 0
    for k in (1, 2, 3, 4):
        hits = [0]*(6*k)
        total = 0
        for j in range(k+1):
            for path in combinations(range(6*k), j):
                weight = 1+sum((i+1)**2 for i in path)
                total += weight
                for i in path:
                    hits[i] += weight
                tests += 1
        assert sum(hits) <= k*total and min(hits)*6 <= total
    return tests


if __name__ == "__main__":
    print(sum(test_moments(d, r) for d in (4, 6, 8, 12) for r in (2, 7, 13)),
          "signed pair powers,", test_tail(216), "tails,", visits(), "visit sets")
