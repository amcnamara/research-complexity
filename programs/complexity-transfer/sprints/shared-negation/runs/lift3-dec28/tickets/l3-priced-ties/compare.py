"""Exact nesting, band, tie and polynomial controls for the price exclusion."""

from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt


def atom(n, k, r, i):
    if i < 0 or i > r or k-i < 0 or k-i > n-r:
        return Q(0)
    return Q(comb(r, i)*comb(n-r, k-i), comb(n, k))


def tails():
    cases = opposite = 0
    for n in range(4, 20, 2):
        k = n//2
        for d in range(1, k+1):
            for r in range(n+1):
                p, q = Q(0), Q(0)
                for i in range(r, -1, -1):
                    a, b = atom(n, k, r, i), atom(n, k+d, r, i)
                    assert p <= q and p+a <= q+b
                    for j in range(5):
                        y = Q(j, 4)
                        err = Q(1, 8)
                        x = min(y+err, 1)
                        assert p-q+a*x-b*y <= a*err
                        opposite += int(a*x > b*y + a*err)
                        cases += 1
                    p, q = p+a, q+b
    assert opposite
    return cases, opposite


def displacements():
    count = gains = forbidden = 0
    # Pick X,Y one coordinate at a time as 00,01 or 11. An omission set
    # may intersect all classes of positions, not just the added ones.
    for n in range(2, 7):
        for pairs in product((0, 1, 2), repeat=n):
            d, k = pairs.count(1), pairs.count(2)
            if d == 0:
                continue
            for mask in range(1 << n):
                u = sum(x == 2 and (mask >> i) & 1 for i, x in enumerate(pairs))
                v = sum(x >= 1 and (mask >> i) & 1 for i, x in enumerate(pairs))
                for w in range(1, d+2):
                    # The greatest favorable cutoff is the lower score.
                    i = k-u
                    reversal = i+w > k+d-v
                    assert reversal == (v-u > d-w)
                    if w + mask.bit_count() <= d:
                        assert not reversal
                    count += 1
                    gains += int(reversal)
                    forbidden += int(reversal and w == d+1 and mask == 0)
    assert forbidden
    return count, gains, forbidden


def cheb(degree, z):
    x, y = 1, z
    for _ in range(degree):
        x, y = y, 2*z*y-x
    return x


def approximate():
    tests = 0
    for n in range(2, 52):
        degree = 8*isqrt(n-1)+8
        norm = cheb(degree, Q(n+1, n-1))
        for w in range(n+1):
            z = 1-cheb(degree, Q(n+1-2*w, n-1))/norm
            assert abs(z - int(w > 0)) < Q(1, 1000)
            tests += 1
    return tests


if __name__ == "__main__":
    print("tie comparisons and adverse equality terms", tails())
    print("displacements, reversals, full-width failures", displacements())
    print("Chebyshev approximations", approximate())
