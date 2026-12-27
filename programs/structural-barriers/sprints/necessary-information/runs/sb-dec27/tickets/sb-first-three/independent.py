"""Exact checks for the seven-value erasure protocol."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def peak_pair(draws):
    counts = Counter(x % 7 for x in draws)
    return max(Fraction(counts[x] + counts[y], counts.total())
               for x, y in combinations(range(7), 2))


def normals(n):
    # One coordinate for each ordered pair, including the repeated labels.
    ones = (1 << (n*n)) - 1

    def normal(g):
        return ones ^ sum(1 << (n*i + j) for i, j in product(g, repeat=2) if i != j)

    pairs = {e: normal(e) for e in combinations(range(n), 2)}
    pivots = {}
    for x in [ones, *pairs.values()]:
        while x and x.bit_length() in pivots:
            x ^= pivots[x.bit_length()]
        assert x
        pivots[x.bit_length()] = x
    for i, j, k in combinations(range(n), 3):
        assert normal((i, j, k)) == pairs[i, j] ^ pairs[i, k] ^ pairs[j, k]
    return len(pivots)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    full = peak_pair(a - b for a, b in product(range(128), repeat=2))
    binary = peak_pair((a - b)*(1 + d % 6)
                       for a, b in product(range(2), repeat=2) for d in range(128))
    assert full <= Fraction(38, 128) and binary <= Fraction(75, 128)
    keep = Fraction(43, 64)
    false = keep*((1-keep)*full + keep*binary)
    assert keep > Fraction(2, 3) and false <= Fraction(172989, 524288) < Fraction(1, 3)
    print("Peak two-residue probabilities", full, binary)
    print("True acceptance", keep, "false upper bound", false)
    print("Independent normals per slot for n = 3 to 12", [normals(n) for n in range(3, 13)])
