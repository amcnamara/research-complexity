"""Finite checks for variable subset sizes and for the margin convention."""

from fractions import Fraction as Q
from itertools import product
from math import comb


def tagged():
    tests = 0
    for n in (61, 79, 128, 257, 401):
        for k in (1, 2, 4, 8, 16, 32):
            denominator = 1 << ((n+k-1)//k-1).bit_length()
            theta = Q(1, denominator)
            assert Q(k, 2*n) < theta <= Q(k, n)
            for a in range(n+1):
                # Scale both totals by denominator^a.
                actual = 2**k*sum(comb(a, j)*denominator**(a-j)
                                  for j in range(min(8*k, a)+1))
                target = 2**k*(denominator+1)**a
                assert 0 <= target-actual <= target*Q(3, 8)**(8*k)
                assert actual >= 2**k*denominator**a
                tests += 1
    return tests


def overlaps():
    tests = 0
    for n in range(1, 7):
        for t in [Q(1, 2), Q(1, 8)]:
            full = [sum(t**j.bit_count() for j in range(1 << n) if j & x == j)
                    for x in range(1 << n)]
            for x, y in product(range(1 << n), repeat=2):
                assert full[x & y]**2/(full[x]*full[y]) == (1+t)**(-(x ^ y).bit_count())
                tests += 1
    return tests


def reciprocal():
    tests = 0
    for b in range(1, 5):
        for pattern in range(1 << (1 << b)):
            f = [(-1)**x.bit_count()*(1+2*((pattern >> x) & 1))
                 for x in range(1 << b)]
            # Clear the denominator 3^(b+1) in the proposed correction.
            a = [3//abs(y) for y in f]
            assert all(v*abs(y) == 3 for v, y in zip(a, f))
            for i in range(b):
                bit = 1 << i
                for x in range(1 << b):
                    if x & bit:
                        a[x] -= a[x ^ bit]
            assert sum(map(abs, a)) <= 3**(b+1)
            tests += 1
    return tests


if __name__ == "__main__":
    print("tagged totals", tagged(), "overlaps", overlaps(), "scaled inverses", reciprocal())
