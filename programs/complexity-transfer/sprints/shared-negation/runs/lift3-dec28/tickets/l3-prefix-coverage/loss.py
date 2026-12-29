"""Counting tests of the prefix loss obstruction.

No search for matrices or witnesses. The toy projections below are prescribed
color multiplicities in dimension two, and the large checks are inequalities.
"""
from fractions import Fraction
from itertools import product
from math import comb


def tail():
    # arbitrary predictions, including duplicate words
    tests = 0
    for k in range(1, 4):
        for cost in range(1, 1 + 2**(k-1)):
            for words in product(range(1 << k), repeat=cost):
                assert 2 * (2**k - len(set(words))) >= 2**k
                tests += 1
    return tests


def small():
    # The three lines of the binary plane are {0,j}.  Count a pair
    # trapped on any such line. Remove the repeated zero intersection.
    cases = 0
    for n in range(4, 25):
        for zero in range(n + 1):
            for a in range(n-zero + 1):
                for b in range(n-zero-a + 1):
                    c = n - zero - a - b
                    hit = sum(comb(zero+x, 2) for x in [a, b, c]) - 2*comb(zero, 2)
                    miss = a*b + a*c + b*c
                    assert hit + miss == comb(n, 2)
                    if n >= 8:
                        assert 6 * hit >= comb(n, 2)
                    cases += 1
    return cases


def subspaces():
    n = 0
    for k in range(4, 65):
        N = 16 * k * 2**k
        assert N // (2**(k+2)) == 4*k
        for t in range(2*k, 6*k+1):
            s = t-k
            assert 8*k - t >= 2*k
            assert 4 * 2**(k*s) * 2 * (8*k)**s <= N**s
            assert (2*k)**k * 2**(k*k+3*k) == N**k
            n += 1
    # exact Gaussian count and sampling without replacement at small orders
    exact = 0
    for k in range(4, 9):
        N = 16 * k * 2**k
        for t in range(2*k, 6*k+1):
            s = t-k
            flats = Fraction(1)
            for j in range(s):
                flats *= Fraction(2**t - 2**j, 2**s - 2**j)
            assert flats.denominator == 1 and flats <= 4 * 2**(k*s)
            assert flats * comb(8*k, s) * 2 < comb(N, s)
            assert comb(8*k-s, k) * 2**(k*k+3*k) >= comb(N-s, k)
            exact += 1
    return n, exact


def scales():
    tested = 0
    for k in range(4, 97):
        for ell in ((k+3)**2, (k+4)**2 - 1):
            P = 1 << ell
            W = (P+1) // (1 << (k+2))
            N = 16 * k * 2**k
            assert W > 0 and P-W-7*ell > 1
            assert (P // (N+1)) * 36*k*2**k >= P
            assert ell - k*k - 5*k >= k + 3 + 6
            assert ell - k*k >= 6*(k+3) - 9
            if k >= 24:
                # Bound the log of the union over even P^8 scans.
                inv = 1 << (k*k+4*k+4)
                assert P // (N+1) > inv * (18*ell + 1)
            tested += 1
    return tested


if __name__ == "__main__":
    print("tail assignments and plane populations", tail(), small())
    print("projection bounds and exact counts", subspaces())
    print("log interval endpoints", scales())
