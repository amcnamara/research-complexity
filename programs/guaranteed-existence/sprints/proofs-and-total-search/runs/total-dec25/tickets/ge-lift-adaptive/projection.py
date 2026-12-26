"""Exact projection, disagreement and benchmark checks."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, sqrt


def central(n):
    return comb(n, n // 2)


def characters(n):
    mean = []
    for k in range(n + 1):
        value = sum(
            (-1) ** j * comb(k, j) * comb(n - k, n // 2 - j)
            for j in range(min(k, n // 2) + 1)
        )
        mean.append(F(value, central(n)))
    assert max(map(abs, mean[1:n])) <= F(1, n - 1)
    return mean


def disagreement(n):
    """Compute the two independent central sets directly in one block."""
    masks = [sum(1 << i for i in neg) for neg in combinations(range(n), n // 2)]
    counts = Counter(x ^ y for x in masks for y in masks)
    for z in range(2**n):
        d = z.bit_count()
        assert counts[z] == (0 if d % 2 else central(d) * central(n - d))
    return counts


def projection(n):
    mean = characters(n)
    counts = disagreement(n)
    # Two parities, one crossing the two blocks, plus their product.
    rows = (0, 1, 2 | (1 << n), 3 | (1 << n))

    def weight(z):
        return sum((-1) ** ((z & row).bit_count()) for row in rows)

    total = sum(
        wx * wy * weight(x | (y << n))
        for x, wx in counts.items()
        for y, wy in counts.items()
    )
    observed = F(total, central(n) ** 4)
    assert observed == 1 + mean[1] ** 2 + mean[1] ** 4 + (mean[2] * mean[1]) ** 2
    assert observed <= 1 + F(3, (n - 1) ** 2)


def price2(n, q, r):
    N = central(n) ** 2
    return max(
        F(1, 4),
        (1 + F(6, N)) / (1 + F(4, q - 1)),
        F(q - r, q) * (1 + F(q - 1, (n - 1) ** 2) + F(6 * q, N)),
    )


if __name__ == "__main__":
    for n in range(3, 11):
        projection(n)
    for n in range(2, 151):
        characters(n)
    H = F(9, 16)
    eps = F(1, 100)
    assert H / 64 < eps
    assert (2 * (H - eps) - 1) / (4 * (H - eps)) == F(21, 442)
    assert (2 * (H - eps) - 1) / (4 * H) == F(7, 150)
    assert eps / (4 * H) == F(1, 225)
    for n in (64, 65, 100, 200, 1000):
        c2 = price2(n, 64, 1)
        assert (c2 < 1) == (n >= 65)
        print(f"n={n}: price ratio <= {sqrt(c2):.10f}")
    print(
        "All one-block Fourier coefficients through 150, mask counts and projected differences for 3..10 passed"
    )
