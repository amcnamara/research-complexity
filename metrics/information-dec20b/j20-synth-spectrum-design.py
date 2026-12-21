"""Exact checks of the design threshold and the transmission conversion."""
from fractions import Fraction as F


def iroot(n, b):
    left, right = 0, n+1
    while right-left > 1:
        mid = (left+right)//2
        if mid**b <= n:
            left = mid
        else:
            right = mid
    return left


if __name__ == '__main__':
    # c = 1/2. Raise to power 32 to avoid rounding R.
    tests = 0
    for j in range(21, 161):
        for n in (2**j-1, 2**j, 2**j+1):
            for b in (8, 5):
                d = iroot(n, b)
                assert d**b <= n < (d+1)**b
                assert (64*d**3)**32 * n**3 < n**32
                tests += 1
    print('thresholds', tests)
    # Unit second moment via equal-weight two-node quadrature on
    # [0,sqrt(3)] for the uniform law. Use x_i^2 = 1 +/- sqrt(3)/2.
    # The node sum is sqrt(3), product 1/2. Power sums recur.
    # Track elements a+b*sqrt(3) exactly.
    sums = [(F(2), F(0)), (F(0), F(1))]
    for _ in range(2):
        a, b = sums[-1]
        c, d = sums[-2]
        sums.append((3*b-c/2, a-d/2))
    assert sums == [(2, 0), (0, 1), (2, 0), (0, F(3, 2))]
    for n in range(4, 1025, 2):
        assert (n//2)*sums[2][0]/n == 1
        assert 4*n >= 7 and (4*n-7)**2 >= 48  # 1+sqrt(3)/2 <= sqrt(n)
    print('second moments', 511)
