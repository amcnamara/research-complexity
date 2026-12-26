"""Exact checks for the extremal profile in the sixth-hour report.

Weights are integer multiples of 1/D. The edge bound applies to arbitrary
real weights. The small grid checks the attaining construction only.
"""

from itertools import product
from fractions import Fraction
from math import comb


def sign_instance(n):
    """Count every flat F edge at a pivot of the majority guard."""
    def target(x):
        return (x & 3) == 3 or (x >> 2) == (1 << (n - 2)) - 1

    def guard(x):
        return x.bit_count() >= n // 2

    pivots = [0] * n
    entries = set()
    for x in range(1 << n):
        entries.add((target(x), guard(x)))
        if x.bit_count() != n // 2 - 1:
            continue
        for i in range(n):
            y = x | (1 << i)
            if not target(x) and not target(y) and guard(y):
                pivots[i] += 1
    assert min(pivots) > 0 and len(entries) == 4
    return sum(pivots)


def profile(p, e, denominator):
    """Compare the two laws on all four pairs of answer and guard bits."""
    t = min(e, p)
    r = max(0, p - 2 * e)
    b = p - t - r
    a = denominator - r - 2 * b
    assert min(a, b, r) >= 0 and a + r + 2 * b == denominator
    law = {}
    errors, margins = [], []
    for f, g in product(range(2), repeat=2):
        old = (denominator - p) * f + p * (1 - g)
        new = a * f + r * (1 - g) + b
        law[f, g] = new
        margins.append((2 * f - 1) * (2 * new - denominator))
        errors.append(abs(new - old))
        # Dropping the pivot condition, F = G needs no NOT even at e = 0.
        if f == g:
            assert old == p + (denominator - 2 * p) * f
    assert max(errors) == t
    assert min(margins) == min(denominator, denominator - 2 * p + 2 * e)
    for f in range(2):
        assert law[f, 0] - law[f, 1] == r


def two_drops(n):
    """Test four observed profile layers. Put all spare increase at one step."""
    m = (n + 1) // 2
    gamma = Fraction((n - 1).bit_length(), n)
    central = comb(n - 1, (n - 1) // 2)
    tail = 0
    weights = {}
    for j in range(n, 0, -1):
        sign = 1 if (j - m + 3) % 2 == 0 else -1
        tail += sign * comb(n, j)
        assert tail == sign * comb(n - 1, j - 1)
        weights[j] = tail
    assert max(map(abs, weights.values())) == central
    both = weights[m - 3] + weights[m + 1]
    assert both > 0
    cases = 0
    for eta in (Fraction(1, 32), Fraction(1, 16), Fraction(1, 10)):
        jump = (1 - gamma) / 2 - 2 * eta
        residual = 1 - 2 * jump
        assert 0 < jump and 0 <= residual <= 1
        bound = jump * both - residual * central
        for weight in weights.values():
            assert jump * both + residual * weight >= bound
            cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    sizes = range(8, 17, 2)
    print("False pivot edges by size", {n: sign_instance(n) for n in sizes})
    D = 64
    cases = 0
    for p, e in product(range(1, D // 2), range(D + 1)):
        profile(p, e, D)
        cases += 1
    print("Profile and error pairs", cases)
    print("Two-drop residual placements", sum(map(two_drops, range(64, 129))))
