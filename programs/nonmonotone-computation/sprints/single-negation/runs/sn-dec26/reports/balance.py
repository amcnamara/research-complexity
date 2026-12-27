"""Finite checks for the supervisor note on support at the balanced endpoint."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def check_design(n):
    h = n // 2
    size = 2 * (n - 1)
    rate = F(n - 2, 4 * (n - 1))
    assert rate.denominator == size
    assert abs(n * rate - round(n * rate)) >= F(1, 6)
    counts = [[0] * n for _ in range(n)]
    for mask in range(1, n):
        for sign in range(2):
            part = [i for i in range(n) if (i & mask).bit_count() % 2 == sign]
            assert len(part) == h
            for i in part:
                counts[i][i] += 1
            for i, j in combinations(part, 2):
                counts[i][j] += 1
    assert all(2 * counts[i][i] == size for i in range(n))
    assert all(counts[i][j] == size * rate for i, j in combinations(range(n), 2))
    assert comb(h, 2) == rate * comb(n, 2)
    constant, other = F(1, 2) + (n - 1) * rate, F(1, 2) - rate
    assert h * h / (n * constant) + (h - F(h * h, n)) / other == n
    print("N, draws, hits in the risky part", n, size, h - 1)


def check_slack(n):
    # Worst permitted label length for the coefficient and both size regimes.
    for s in range(n):
        charge = F(15 * n, 128) * min(F(1280 * s, 2 * n), 1)
        assert charge >= 3 * min(s, F(n, 32))
    for u in range(n + 1):
        if min(u, n-u) * 4 < n:
            assert n*n//4 - u*(n-u) - F(n*n, 32) >= F(n*n, 32)
        elif 2*u != n:
            assert n*n//4 - u*(n-u) >= 1
    assert F(90, n**2) < F(1, 6*n)
    for a in (1, 2, 6, 20):
        assert F(10, n**(a+2)) < F(1, 2*(n-1)*n**a)


if __name__ == "__main__":
    for power in range(2, 9):
        check_design(2**power)
    for power in range(11, 16):
        check_slack(2**power)
    print("charge, imbalance and precision checks passed")
