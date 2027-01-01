"""Rational checks on the explicit Hamming shells. No optimization step."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def clique(j):
    return (j - 1) * (j - 2) // 2


def bits(x, m):
    return [(x >> i) & 1 for i in range(m)]


def shell_point(m, x, alpha):
    """The weighted singleton/doubleton formula, in original moment coordinates."""
    pairs = list(combinations(range(m), 2))
    mass = m + F(len(pairs), m)
    # In the coordinates flipped around x, each bit occurs once in
    # the first shell and m-1 times in the second. Each pair occurs once.
    single = (1 + F(m - 1, m)) / (mass - alpha)
    double = F(1, m) / (mass - alpha)
    c = bits(x, m)
    y = [v + (1 - 2 * v) * single for v in c]
    yy = {}
    for i, j in pairs:
        a, b = c[i], c[j]
        yy[i, j] = a * b + (a + b - 4 * a * b) * single
        yy[i, j] += (1 - 2 * a) * (1 - 2 * b) * double
    return y, yy


def facet_gap(y, yy, center):
    c = bits(center, len(y))
    # Evaluate 1 - sum of complemented singles + sum of complemented pairs.
    gap = 1 - sum(a + (1 - 2 * a) * v for a, v in zip(c, y))
    for (i, j), v in yy.items():
        a, b = c[i], c[j]
        gap += a * b + (1 - 2 * a) * b * y[i] + (1 - 2 * b) * a * y[j]
        gap += (1 - 2 * a) * (1 - 2 * b) * v
    return gap


def check(m):
    mass = m + F(m - 1, 2)
    dimension = m + comb(m, 2)
    count = 0
    for x in (0, sum(1 << i for i in range(0, m, 2))):
        assert sum(clique((x ^ w).bit_count()) == 0 for w in range(1 << m)) == dimension
        # One comparison per distance, including the opposite center.
        for d in range(3, m + 1):
            for alpha in (F(0), F(d - 1, 4)):
                y, yy = shell_point(m, x, alpha)
                for j in range(m + 1):
                    other = x ^ ((1 << j) - 1)
                    gap = facet_gap(y, yy, other)
                    if j == 0:
                        assert gap == -alpha / (mass - alpha)
                    else:
                        assert gap >= 1 / (mass - alpha)
                    count += 1
    return count


if __name__ == "__main__":
    print(sum(check(m) for m in range(4, 13)), "exact facet comparisons")
