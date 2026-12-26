"""Independent small counts and support control for the count obstruction."""

from collections import Counter
from fractions import Fraction as F
from math import comb
from itertools import product


def group(n, k, r):
    return {
        u: comb(r, u) * comb(n - r, k - u)
        for u in range(max(0, k + r - n), min(k, r) + 1)
    }


def split(first, second):
    n = first + second
    shifts = 0
    checks = 0
    for a in range(first + 1):
        for b in range(second + 1):
            shifts += 1
            mask = (1 << a) - 1 + (((1 << b) - 1) << first)
            table = Counter()
            for w in range(2**n):
                if w.bit_count() % 2:
                    continue
                k = (w & ((1 << first) - 1)).bit_count()
                h = (w >> first).bit_count()
                table[k, h, (mask ^ w).bit_count()] += 1
            for k, h in product(range(first + 1), range(second + 1)):
                if (k + h) % 2:
                    continue
                A = group(first, k, a)
                B = group(second, h, b)
                normal = comb(first, k) * comb(second, h)
                assert sum(A.values()) * sum(B.values()) == normal
                expected = F(k * a, first) + F(h * b, second)
                for s in range((a + b) % 2, n + 1, 2):
                    target = (k + h + a + b - s) // 2
                    total = sum(v * B.get(target - u, 0) for u, v in A.items())
                    assert total == table[k, h, s]
                    assert 2 * (target - expected) == F(n, 2) - s + (
                        k - F(first, 2)
                    ) * (1 - F(2 * a, first)) + (h - F(second, 2)) * (
                        1 - F(2 * b, second)
                    )
                    checks += 1
    return shifts, checks


def aligned(n):
    s = n // 2
    for r in range(n + 1):
        dist = group(n, s, r)
        total = comb(n, s)
        mean = F(s * r, n)
        variance = sum((u - mean) ** 2 * v for u, v in dist.items()) / total
        assert variance == F(r * s * (n - s) * (n - r), n * n * (n - 1))
        assert 4 * variance <= 2 * r


if __name__ == "__main__":
    counts = [split(i, n - i) for n in range(2, 11) for i in range(1, n)]
    print(
        "Two-group shifts",
        sum(a for a, _ in counts),
        "conditional counts",
        sum(b for _, b in counts),
    )
    for n in range(2, 65):
        aligned(n)
    print("Sampling variance through 64 passed")
