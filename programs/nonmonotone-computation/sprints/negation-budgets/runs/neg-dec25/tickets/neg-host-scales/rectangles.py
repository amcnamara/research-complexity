"""Finite identities for the three-axis example, over binary vector spaces."""

from collections import Counter
from itertools import product


def rank_one(d, u, v):
    return sum(v << (d * i) for i in range(d) if (u >> i) & 1)


def generated(elements):
    states = {0}
    for a in elements:
        states |= {b ^ a for b in states}
    return states


def check(d):
    size = 2 ** d
    labels = [1, *range(1, size)]
    shift = [[rank_one(d, u, v) for v in labels] for u in labels]
    # Differences at fixed second index, fixed first index, and over all indices.
    for line in [*shift, *zip(*shift)]:
        assert len(generated(t ^ line[0] for t in line)) == size
    entries = [t for line in shift for t in line]
    assert len(generated(t ^ entries[0] for t in entries)) == 2 ** (d * d)
    count = Counter(entries)
    for mask in range(1, 2 ** (d * d)):
        ones = sum(n for word, n in count.items() if (mask & word).bit_count() % 2)
        assert len(entries) <= 4 * ones <= 3 * len(entries)
    # In fixed-axis classes the translations identify with one vector factor.
    for mask in range(1, size):
        ones = sum((mask & u).bit_count() % 2 for u in labels)
        assert size <= 2 * ones and 4 * ones <= 3 * size
    return len(entries), 2 ** (d * d) - 1, size - 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    for dimension in (2, 3, 4):
        print(dimension, check(dimension))
