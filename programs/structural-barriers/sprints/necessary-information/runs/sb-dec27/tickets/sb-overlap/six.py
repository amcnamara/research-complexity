"""Compare two six-bit masks by packing arbitrary changes of all six bits."""

from fractions import Fraction
from functools import lru_cache


def histogram(columns):
    # The i-th column marks the answers changed by flipping physical bit i.
    flips = [0]
    for column in columns:
        flips += [x ^ column for x in flips]
    assert len(set(flips)) == 64
    counts = [0] * 7
    for e in range(64):
        changes = [mask for mask in range(1, 64)
                   if (e ^ flips[mask]).bit_count() != e.bit_count()]

        @lru_cache(None)
        def best(available):
            return max((1 + best(available ^ s) for s in changes
                        if s & available == s), default=0)

        counts[best(63)] += 2 ** (6 - e.bit_count())
    assert sum(counts) == 3**6
    mean = Fraction(sum(i * v for i, v in enumerate(counts)), 3**6)
    assert mean == Fraction(14, 3)
    print(columns, counts[3:], mean)
    return counts[3:]


if __name__ == "__main__":
    assert histogram((3, 2, 12, 8, 48, 32)) == [64, 240, 300, 125]
    assert histogram((3, 6, 4, 24, 48, 32)) == [0, 324, 324, 81]
