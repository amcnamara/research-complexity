"""Seat 1. Exact pointwise certificate for the four-report simulator."""

from fractions import Fraction
from itertools import product

REPORTS = range(4)


def rule(bits):
    """Input singleton bits followed by pair bits 01, 02, 03."""
    a = bits[:4]
    s = sum(a)
    # Each remaining pair is complementary to one of 01, 02, 03.
    d = sum(bits[4:])
    t = [d] + [2 - d + 2 * p for p in bits[4:]]
    loss = sum(max(s - t[i], 0) for i in REPORTS if not a[i])
    charge = Fraction(loss, s) if s else Fraction(0)
    r = [s + charge if a[i] else min(s, t[i]) for i in REPORTS]
    k = [Fraction(4 * a[i] + t[i] - r[i], 6) for i in REPORTS]
    return k, r, loss


def check():
    maxima = [0] * 5
    for bits in product((0, 1), repeat=7):
        k, r, loss = rule(bits)
        s = sum(bits[:4])
        maxima[s] = max(maxima[s], loss)
        assert 0 <= loss <= s
        assert sum(k) == 1 and min(k) >= 0
        assert sum(r) == 4 * s and 0 <= min(r) <= max(r) <= s + 1
        # Reconstruct the chosen edges directly from the three pair answers.
        edges = []
        for j, bit in enumerate(bits[4:], 1):
            pair = {0, j}
            edges.append(pair if bit else set(REPORTS) - pair)
        w = [4 * bits[i] + sum(i in e for e in edges) - s for i in REPORTS]
        assert sum(w) == 6
        for i in REPORTS:
            assert 6 * k[i] - w[i] == s - r[i]
            for j in range(i):
                assert r[i] + r[j] >= s
        for event in product((0, 1), repeat=4):
            delta = sum(6 * k[i] - w[i] for i in REPORTS if event[i])
            assert abs(delta) <= loss
    assert maxima == [0, 1, 2, 3, 0]
    print("128 patterns, 2048 event checks, maximum loss by count", maxima)


if __name__ == "__main__":
    check()
