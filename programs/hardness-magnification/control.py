"""Finite sanity checks for BASELINE.md. Run with python3 -B control.py."""
from fractions import Fraction
from math import comb, factorial
from itertools import product


def affine_density():
    # A rational lower bound on exp(-1/2) by the alternating series.
    lo = sum(Fraction((-1)**i, 2**i * factorial(i)) for i in range(6))
    count = 0
    for w in range(16, 257):
        for r in range(1, w // 2 + 1):
            m = 2**w
            assert Fraction(r * 2**r, m) <= Fraction(1, 32)
            assert 2 * (lo - Fraction(r * 2**r, m)) - 1 > Fraction(1, 8)
            assert Fraction(comb(m, 2), m*m - m) == Fraction(1, 2)
            count += 1
    return count


def toy_changes():
    # Outside the large-width estimate. Check translations and disjoint
    # witnesses for a two-word list and every choice of one affine test.
    size = 4
    accept = lambda x: (x >> 2) != (x & 3)
    directions = [h for h in range(16)
                  if all(accept(x) == accept(x ^ h) for x in range(16))]
    assert directions == [a * 5 for a in range(size)]
    tests = 0
    for mask, offset, h in product(range(1, 16), range(2), range(16)):
        bit = lambda x: (x & mask).bit_count() % 2 ^ offset
        if bit(h) == bit(0):
            continue
        left = {x for x in range(16) if not bit(x) and accept(x) and accept(x ^ h)}
        right = {x ^ h for x in left}
        assert not (left & right) and all(map(bit, right))
        assert len(left) == len(right) >= 2
        tests += 1
    return tests


if __name__ == "__main__":
    print(affine_density(), "rational comparisons,", toy_changes(), "affine cells")
