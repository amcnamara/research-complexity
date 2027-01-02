"""Check the two adverse arrays against the hypotheses of the diagonal test."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def common_core(r, leaves, weights):
    c = [int(i < r - 1) for i in range(3 * r)]
    w = [0] * (r - 1) + weights + [0] * (2 * r + 1 - leaves)
    mass = sum(w)
    masks = [(set(range(r - 1)) | {i}, v) for i, v in enumerate(w) if v]
    assert len(masks) == leaves
    # Columns are in the span of c and w. The diagonal is auxiliary.
    for i, j in combinations(range(3 * r), 2):
        pair = sum(v for mask, v in masks if i in mask and j in mask)
        assert pair == mass * c[i] * c[j] + w[i] * c[j] + c[i] * w[j]
    assert {mass * a * a + 2 * a * b for a, b in zip(c, w)} == {0, mass}


def two_rare_blocks(r, depth):
    # Within each block average over all subsets of the prescribed size.
    def pair(counts, i, j):
        a, b = counts[i], counts[j]
        return a * (b - (i == j)) / (r * (r - (i == j)))

    tie = [(Q(1), Q(2), Q(r - 3)), (Q(2), Q(1), Q(r - 3))]
    formal = (Q(3, 2), Q(3, 2), Q(r - 3))
    mass = 4 * r**2 * (r - 1) * 2**depth
    for eps in (Q(0), Q(1, 2**depth)):
        z = {}
        for i, j in product(range(3), repeat=2):
            base = sum(pair(t, i, j) for t in tie) / 2
            x = mass * ((1 - eps) * base + eps * pair(formal, i, j))
            assert x > 0 and x.denominator == 1
            a = x.numerator
            # The registered field width exceeds d squared for these sizes.
            carry = 2**(depth + 2) - 1
            assert (a + carry).bit_length() < comb(3 * r, 2)**2
            assert (a + carry) - carry == a
            z[i, j] = x / mass
        # Giving every diagonal the within-block reading leaves three row types.
        assert z[0, 0] == z[1, 1]
        for i in range(3):
            row = r * sum(z[i, j] for j in range(3)) - z[i, i]
            assert row == (r - 1) * formal[i] / r
            if i < 2:
                assert 1 - r * row / (r - 1) + comb(r, 2) * z[i, i] == -eps / 8


if __name__ == "__main__":
    for size, count in product((16, 19), range(7, 18)):
        common_core(size, count, [1] * count)
        common_core(size, count, [2**i for i in range(count)])
    for size, bits in product((11, 12, 17, 32), (0, 1, 37, 257, 2048)):
        two_rare_blocks(size, bits)
    print("44 core laws and 20 pairs of a tie and a strict violation passed")
