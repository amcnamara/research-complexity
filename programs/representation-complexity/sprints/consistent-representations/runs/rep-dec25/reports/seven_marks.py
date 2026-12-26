"""Exact checks of the specified mixtures for seven independent parity tilts."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial

ROWS = (
    ((1, 2, 4), 1158),
    ((1, 2, 12), 633),
    ((1, 2, 28), 150),
    ((1, 2, 60), 19),
    ((1, 2, 124), 1),
    ((1, 6, 10), 87),
)


def words(generators):
    a, b, c = generators
    row = [i*a ^ j*b ^ k*c for i, j, k in product(range(2), repeat=3)]
    assert len(set(row)) == 8 and min(row) == 0 and max(row) < 128
    return row


def layer_sums(masses):
    layers = [0] * 8
    for x, mass in enumerate(masses):
        layers[x.bit_count()] += mass
    return layers


def check_profiles():
    assert sum(m for _, m in ROWS) == 2048
    counts = Counter()
    for basis, multiplicity in ROWS:
        row = words(basis)
        for sigma in permutations(range(7)):
            for x in row:
                mask = sum(1 << sigma[i] for i in range(7) if x >> i & 1)
                counts[mask] += multiplicity
    target = [F(3**(7-x.bit_count()), 4**7) for x in range(128)]
    approx = [F(counts[x], 8*2048*factorial(7)) for x in range(128)]
    assert sum(target) == sum(approx) == 1
    assert layer_sums(target) == [F(comb(7, j)*3**(7-j), 16384) for j in range(8)]
    assert layer_sums(approx) == [
        F(x, 16384) for x in (2048, 5167, 5171, 2835, 952, 189, 21, 1)
    ]
    assert all(q >= p for p, q in zip(target[1:], approx[1:]))
    delta = sum(abs(p-q) for p, q in zip(target, approx))/2
    assert delta == target[0]-F(1, 8) == F(139, 16384)
    assert delta < F(1, 100) < target[0]+target[64]-F(1, 8) == F(217, 4096)
    # Proportionally scaling all nonzero layers misses the even-parity constraint.
    scaled_even = F(1, 8)+F(7, 8)*sum(layer_sums(target)[2::2])/(1-target[0])
    assert scaled_even < F(1, 2)
    print("128 cells, 6 x 5040 permutations, TV", delta, "scaled even", scaled_even)


def check_count_lift():
    # Masks for the four defining equations in each unpermuted row.
    checks = (
        (8, 16, 32, 64),
        (12, 16, 32, 64),
        (12, 20, 32, 64),
        (12, 20, 36, 64),
        (12, 20, 36, 68),
        (14, 16, 32, 64),
    )
    for (basis, _), masks in zip(ROWS, checks, strict=True):
        row = set(words(basis))
        for n in (1, 2):
            good = Counter()
            for x in range(1 << (7*n)):
                sizes = [(x >> (j*n) & ((1 << n)-1)).bit_count() for j in range(7)]
                cell = sum((k % 2) << j for j, k in enumerate(sizes))
                counts = tuple(sum(sizes[j] for j in range(7) if m >> j & 1)
                               for m in masks)
                assert all(k % 2 == 0 for k in counts) == (cell in row)
                if cell in row:
                    good[cell] += 1
            assert good == Counter({v: 2**(7*(n-1)) for v in row})
    print("Count equations agree on every word for lengths 1 and 2 in all six rows.")


if __name__ == "__main__":
    check_profiles()
    check_count_lift()
