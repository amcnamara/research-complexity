"""Check the two-tilt receiving comparison with exact aggregate word counts."""

from fractions import Fraction as F
from math import comb


def b(n):
    return F(comb(n, n // 2), 2**n)


def check(n):
    m = 4 ** (n - 1)
    eps = F(1, 100)
    H = F(9, 16)
    A = H - eps
    h, t = H / m, A / m
    v = F(1, 400 * m)
    assert t == 221 * v
    flat = tuple(k * m * v for k in (221, 79, 75, 25))
    target = tuple(F(k, 16) for k in (9, 3, 3, 1))
    assert sum(flat) == 1 and sum(abs(x - y) for x, y in zip(flat, target)) == 2 * eps

    # Normalized clipped margin, multiplied by b_n^2.
    def scaled(groups, cap):
        mass = sum(k * x for k, x in groups)
        hits = sum(k * min(x, cap) for k, x in groups)
        return (hits - (1 - mass)) / (4 * m * cap)

    base = F(7, 150)
    improved = F(21, 442)
    assert scaled([(m, t)], h) == base
    assert scaled([(m, t)], t) == improved > base
    # Single and pair tests at the comparison heights.
    B = comb(n, n // 2)
    assert t * B**2 <= 1
    assert v * max(B * 2**n, comb(2 * n, n)) <= 1
    assert (1 - F(79 + 75 + 25, 221)) / 4 == improved
    assert (1 - F(79 + 75 + 25, 221)) / (4 * b(n)**2) == improved / b(n)**2

    # Delete mass greedily in the heavy cell while preserving the same cell totals.
    j, remainder = divmod(eps, h)
    groups = [(j, F(0)), (1, h - remainder), (m - j - 1, h)]
    assert sum(k for k, x in groups) == m
    assert sum(k * x for k, x in groups) == A
    assert sum(k * abs(x - h) for k, x in groups) == eps
    assert scaled(groups, h) == base
    loss = improved - scaled(groups, t)
    assert F(j, 4 * m) <= loss <= F(j + 1, 4 * m)
    assert abs(loss - F(1, 225)) <= F(1, 4 * m)
    assert scaled(groups, t) < base


if __name__ == "__main__":
    for n in range(3, 201):
        check(n)
    print("198 equal-mass comparisons and cap controls passed")
