"""Exact checks for summary-aware clipping, with deterministic partitions."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import prod

letters = range(3)
half = F(1, 2)


def erasure(mask, summary, x):
    # The proposal is uniform other on reveals and uniform at the blank.
    # Use the target independent of the observation given the state.
    target, cap = defaultdict(F), defaultdict(F)
    outside = F(0)
    for y in [x, 3]:
        inside = (mask >> y) & 1
        outside += half * (1-inside)
        for z in letters:
            key = summary(y), z
            target[key] += half * F(x != z, 2)
            proposal = F(y != z, 2) if y < 3 else F(1, 3)
            cap[key] += F(6, 5)*inside*half*proposal
    return sum(max(0, mass-cap[k]) for k, mass in target.items()) - outside


def bit_gain():
    count = 0
    for partition in [lambda y: 0, lambda y: y == 3, lambda y: y]:
        for mask, x in product(range(16), letters):
            def refined(y):
                return partition(y), (mask >> y) & 1

            original = erasure(mask, partition, x)
            split = erasure(15, refined, x)
            full = erasure(15, lambda y: y, x)
            assert original <= split <= full == F(1, 10)
            count += 1
    for x in letters:
        assert erasure(15, lambda y: 0, x) == 0
        assert erasure(8, lambda y: 0, x) == F(1, 10)
        assert erasure(15, lambda y: y == 3, x) == F(1, 10)
    return count


def noisy_row(x, y):
    return prod(half * (F(i == j) if j < 3 else F(8 if i == j-3 else 5, 18))
                for i, j in zip(x, y))


def noisy(n):
    words = list(product(letters, repeat=n))
    cells = defaultdict(list)
    for y in product(range(6), repeat=n):
        cells[tuple(-1 if i < 3 else i-3 for i in y)].append(y)
    assert len(cells) == 4**n
    # Every input intersects each cell in exactly one supported word.
    tested = 0
    for x in words:
        for group in cells.values():
            assert sum(noisy_row(x, y) > 0 for y in group) == 1
            tested += 1
    return tested


def proportional():
    # Each cell has two disjoint proportionality classes. Both input
    # states in the first class give the same conditional split.
    weights = [(F(1, 4), F(3, 4)), (F(2, 3), F(1, 3))]
    count = 0
    for s, a, b, l in product(weights, range(6), range(6), range(1, 5)):
        target = [F(a, 5), F(5-a, 5)]
        proposal = [F(b, 5), F(5-b, 5)]
        L = F(l+2, 3)
        coarse = sum(max(0, p-L*q) for p, q in zip(target, proposal))
        fine = sum(max(0, w*p-L*w*q) for w in s for p, q in zip(target, proposal))
        assert fine == coarse
        count += 1
    return count


if __name__ == "__main__":
    print("erasure refinements", bit_gain())
    print("noisy input-cell pairs", sum(noisy(n) for n in range(1, 5)))
    print("proportional splits", proportional())
