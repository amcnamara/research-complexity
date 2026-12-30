"""Exact price interpolation and second differences, including negative slopes."""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor


def test(bound, m, threshold):
    g = 8 * m * bound**3
    n = 2 * bound * g
    scale = 2 * (threshold + 1)
    pairs = negative = checks = 0
    for a, b, c, d in product(range(-bound, bound + 1), repeat=4):
        det = a * d - b * c
        if not det or a <= 0:
            continue
        pairs += 1
        negative += int(det < 0)
        sign = 1 if det > 0 else -1
        delta = abs(det)
        low, high = sorted(
            (F(b, a), F((4 * bound - 1) * b + d, (4 * bound - 1) * a + c))
        )
        assert high - low >= F(1, 4 * bound**3)
        start = ceil(g * low)
        assert -n <= start and start + m <= floor(g * high) <= n
        values = []
        for i in range(start, start + m + 1):
            left = sign * (d * g - c * i)
            right = sign * (a * i - b * g)
            assert min(left, right) >= 0 and left + right <= 2 * g * delta
            u, v = left * a + right * c, left * b + right * d
            assert (u, v) == (g * delta, i * delta)
            # Unimodality on integer indices, including both endpoints.
            best = scale * (2 * g * i * v - i * i * u)
            assert best == scale * g * delta * i * i
            assert all(
                scale * (2 * g * j * v - j * j * u) < best
                for j in (i - 1, i + 1)
                if -n <= j <= n
            )
            values.append(best)
        for i in range(0, m, 2):
            error = g - 1
            residual = values[i] + values[i + 2] - 2 * values[i + 1] - 4 * error
            assert residual > 2 * (2 * threshold * g * delta)
            checks += 1
    return pairs, negative, checks


if __name__ == "__main__":
    print("ordered comparisons, negative determinants, triples", test(4, 16, 37))
