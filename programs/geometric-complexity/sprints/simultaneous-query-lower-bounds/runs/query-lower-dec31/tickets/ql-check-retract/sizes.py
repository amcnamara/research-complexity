"""Independent integer checks of the common size choice in the pinned schedule."""

from fractions import Fraction as Q
from math import prod


ARITIES = (5, 4, 3, 2)
BASE = 2880
D6 = 104**6 * BASE**41
C = 20 * 2048**5
T = 356515000


def first_integer(z, power):
    low, high = 0, 1 << ((z.bit_length() + power - 1) // power)
    while high - low > 1:
        mid = (high + low) // 2
        if mid**power >= z:
            high = mid
        else:
            low = mid
    assert low**power < z <= high**power
    return high


def levels(h):
    return [5]*h + [4]*(2*h) + [3]*(2*h) + [2]*(2*h)


def certificates():
    rho = {}
    for a in ARITIES:
        b, d = 104*a, 7*a-6
        # Upper ratio for the geometric series over sizes of cell sets.
        assert 6*(d-1) == 7*(d-a)
        assert 6*(3*b)**d < d**d * 1024**(d-a)
        rho[a] = Q(b+1-2*d, b)
        assert 0 < rho[a] < Q(15, 16)
    assert prod(levels(1)) == BASE and 104**12 < BASE**7
    G = prod(a*rho[a] for a in levels(1))
    # Bracket the input-size multiplier instead of computing logarithms.
    assert G > 1460
    assert (42*BASE**2)**18 < D6 < T**18
    assert 1460**1027 > T**380 and 100*380 > 37*1027
    print("All four collision sums, gain > 1460, exponent 380/1027 and decay passed")
    return rho, G


def audit(h, rho, G):
    n = BASE**h
    q = 1024
    while q**6 < 1024**6*n**7:
        q *= 2
    assert 104**(2*h) <= q and q**6 < 2048**6*n**7
    paths = cap = 1
    total = 0
    for i, a in enumerate(levels(h)):
        assert n % (cap*a) == 0
        groups = n // (cap*a)
        assert paths*groups*a == n*104**i
        total += paths*groups*q**a
        cap *= a
        paths *= 104*a
    assert cap == n and paths == n*104**(7*h)
    total += paths*q
    common = n*104**h*q**5
    assert Q(total, common) <= Q(4, 103) + Q(1, q) < 1
    assert (2*total)**6 < C**6 * D6**h

    charge = activity = Q(1)
    for a in reversed(levels(h)):
        charge *= rho[a]
        activity += charge
    assert n*charge == G**h and activity < 16

    # Extreme inputs in this interval and the two adjacent inputs.
    first = first_integer(C**6 * D6**h, 18)
    after = first_integer(C**6 * D6**(h+1), 18)
    for u, expected in [(first-1, h-1), (first, h), (after-1, h), (after, h+1)]:
        assert C**6 * D6**expected <= u**18 < C**6 * D6**(expected+1)
    # Check the storage/decay endpoint and the opposite lower-bound endpoint.
    assert total + first**2 <= first**3 and n**2*42**h < first
    assert (after-1)**3 < C*T**(3*(h+1))
    return first, after


if __name__ == "__main__":
    factors, gain = certificates()
    intervals = [audit(h, factors, gain) for h in range(1, 41)]
    assert all(x[1] == y[0] for x, y in zip(intervals, intervals[1:]))
    print("40 consecutive height intervals passed. First interval [start, end)", intervals[0])
