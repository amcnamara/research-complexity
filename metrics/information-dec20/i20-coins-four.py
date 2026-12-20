"""Finite controls for the four-label private and shared rate comparison."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import log2

alphabet = range(4)


def check_permutations():
    # One position, two labels, all 8! orders. Compare decoded U on
    # erasure and reveal, including an invalid competitor on erasure.
    pairs = list(product(alphabet, range(2)))
    for x in alphabet:
        chosen, missed = Counter(), 0
        for order in permutations(pairs):
            u, j = next((a, b) for a, b in order if a != x)
            chosen[u] += 1
            blank = next(a for a, b in order if b == j)
            reveal = next(a for a, b in order if b == j and a != x)
            assert reveal == u
            assert (blank != u) == (blank == x)
            missed += blank != u
        assert sorted(chosen.values()) == [13440] * 3
        assert F(missed, chosen.total()) == F(1, 7)


def channel(x, u):
    # The reveal gives a uniform choice among the other valid letters.
    assert x != u
    return [F(2, 3) if z == u else F(z != x, 6) for z in alphabet]


def check_channel():
    for x in alphabet:
        valid = [u for u in alphabet if u != x]
        rows = [channel(x, u) for u in valid]
        assert all(sum(row) == 1 for row in rows)
        assert [sum(row[z] for row in rows) / 3 for z in alphabet] == [
            F(z != x, 3) for z in alphabet
        ]
        for u, row in zip(valid, rows, strict=True):
            assert 3 * row[u] == 2
            assert all(3 * row[z] == F(1, 2) for z in valid if z != u)


def check_supports():
    # Exact ratios, then a numerical diagnostic for the slope.
    subsets = [set(i for i in alphabet if mask & (1 << i)) for mask in range(1, 16)]
    pairs = [(s, t) for s in subsets for t in subsets if s.isdisjoint(t)]
    assert len(pairs) == 50
    slope = log2(3 / 2)
    scores = [log2(len(s)) + slope * log2(len(t)) for s, t in pairs]
    assert abs(max(scores) - log2(3)) < 1e-12
    assert {
        (len(s), len(t)) for (s, t), v in zip(pairs, scores, strict=True)
        if abs(v - max(scores)) < 1e-12
    } == {(3, 1), (2, 2)}
    d = log2(4 / 3)
    print(f"Public {2*d/3:.9f}, private in [{(2+slope)*d/3:.9f}, {(2*d+1)/3:.9f}]")


if __name__ == "__main__":
    check_permutations()
    check_channel()
    check_supports()
    print("Checked 4 inputs x 8! orders, 12 ideal channel rows, 50 disjoint support pairs.")
