"""Small exact checks for report simulation by switching on reveals."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
from random import Random


def valid(x, u):
    return all(a != b for a, b in zip(x, u, strict=True))


def observe(x, mask):
    return tuple(None if blank else a for a, blank in zip(x, mask, strict=True))


def report(y, u):
    return tuple(b if a is None else (-a - b) % 3 for a, b in zip(y, u, strict=True))


def predicted(n, m):
    def agreement(r):
        a = F(2, 3) ** r
        return m * a / (1 + (m - 1) * a)

    return sum(comb(n, r) * agreement(r) for r in range(n + 1)) / 2**n


def trial(order, x, sensors, target):
    u, label = next((u, j) for u, j in order if valid(x, u))
    ideal, actual = Counter(), Counter()
    misses = 0
    for y in sensors:
        v = next(v for v, j in order if j == label and valid(y, v))
        misses += v != u
        ideal[report(y, u)] += 1
        z = report(y, v)
        assert valid(x, z) == (v == u)
        actual[z] += 1
    assert ideal == target
    # A mismatch produces an invalid letter on some erased coordinate.
    overlap = sum((target & actual).values())
    assert len(sensors) - overlap == misses
    return F(misses, len(sensors))


def check(n, m):
    words = list(product(range(3), repeat=n))
    pairs = list(product(words, range(m)))
    if n == 1:
        orders = list(permutations(pairs))
    else:
        rng = Random(20261220)
        orders = [rng.sample(pairs, len(pairs)) for _ in range(3 * n**2)]
    worst = first = F(0)
    for x in words:
        sensors = [observe(x, b) for b in product((0, 1), repeat=n)]
        target = Counter(z for z in words if valid(x, z))
        losses = [trial(order, x, sensors, target) for order in orders]
        if n == 1:
            assert sum(losses) / len(losses) == 1 - predicted(n, m)
        first = max(first, losses[0])
        worst = max(worst, min(losses))
    assert worst <= F(n + 1, n) * (1 - predicted(n, m))
    print(f"n={n}, labels={m}, orders={len(orders)}, first-table max={first}, menu max={worst}")


if __name__ == "__main__":
    check(1, 2)  # Exhaustive permutation expectation.
    check(4, 1)  # Stress decoding errors within each table.
    for size in range(2, 5):
        check(size, 2**size.bit_length())  # Fixed finite menus as controls.
