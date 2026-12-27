"""Finite checks for the fixed-pool movement note. Uses integer weights."""
from collections import Counter
from itertools import permutations
from math import comb


def diagonal(h):
    row = [1] * (h + 1)
    for _ in range(h):
        new = [1]
        for i in range(h):
            new.append(new[-1] + row[i] + row[i + 1])
        row = new
    return row[h]


def triangle(x):
    return x * (x + 1) // 2


def mass(a, ell):
    rank = previous = squares = 0
    for m in range(a + 1):
        count = comb(m, ell)
        rank += (triangle(count) - triangle(previous)) << (a - m)
        squares += count**2 << (a - m)
        previous = count
    assert 4 * rank >= squares
    if a >= 4 * ell:
        assert squares >= diagonal(ell) << a
        for s in range(2 * ell + 1):
            assert sum(comb(m, s) << (a - m) for m in range(a + 1)) >= 1 << a
    return rank


strings = orders = 0
for a in range(13):
    for ell in range(min(a, 6) + 1):
        leaves = Counter()
        for x in range(1 << a):
            strings += 1
            ones = tuple(j for j in range(a) if x >> j & 1)
            if len(ones) >= ell:
                leaves[ones[:ell]] += 1
        assert len(leaves) == comb(a, ell)
        for label, weight in leaves.items():
            m = label[-1] + 1 if label else 0
            assert weight == 1 << (a - m)
        weights = sorted(leaves.values(), reverse=True)
        best = mass(a, ell)
        assert sum(j * w for j, w in enumerate(weights, 1)) == best
        if len(weights) <= 6:
            for order in permutations(weights):
                orders += 1
                assert sum(j * w for j, w in enumerate(order, 1)) >= best

for h in range(33):
    assert diagonal(h) == sum(2**j * comb(h, j)**2 for j in range(h + 1))
    assert diagonal(h + 1) <= 6 * diagonal(h)
    for a in (4 * h, 4 * h + 1, 6 * h + 2):
        mass(a, h)
print(strings, "middle strings with degree counted,", orders, "rank orders, 33 diagonals")
