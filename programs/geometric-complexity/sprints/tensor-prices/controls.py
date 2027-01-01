"""Finite controls for TRANSFER.md. Run with python3 -B, without optimization."""
from fractions import Fraction
from itertools import combinations, product
from math import isclose, pi, sqrt


def loss(hits):
    return (hits - 1) * (hits - 2) // 2


def normalization():
    # E|g| for a one-dimensional standard Gaussian. No sampling.
    scale = sqrt(pi / 2)
    for distance in (0, 1, 2, 7, 11):
        separated = scale * sqrt(2 / pi) * distance
        expected_max = distance / sqrt(2 * pi)
        assert isclose(separated, distance)
        assert isclose(separated, sqrt(2 * pi) * expected_max)
    for q in range(2, 257):
        # Independent log-rank maxima across the two gaps exceed the sum budget.
        assert (q + 1) ** 2 > 4 * q


def five_cycle():
    d = Fraction(1, 32)

    def entry(i, j):
        return (1, d, 1 / d, 1 / d, d)[(i - j) % 5]

    independent = [mask for mask in range(32)
                   if all(not ((mask >> i & 1) and (mask >> ((i + 1) % 5) & 1))
                          for i in range(5))]
    assert max(mask.bit_count() for mask in independent) == 2
    assert (2 + 3 * d) ** 2 < 5
    seen = set()
    for s in range(5):
        chosen = [(i, (2 * i + s) % 5) for i in range(5)]
        for (i, u), (j, v) in product(chosen, repeat=2):
            assert entry(i, j) * entry(u, v) == 1
        assert seen.isdisjoint(chosen)
        seen.update(chosen)
    assert len(seen) == 25


def small_shifts():
    checks = 0
    for epsilon in (Fraction(1, 2), Fraction(1, 1024), Fraction(1, 2**64)):
        for x, y in product(range(32), repeat=2):
            h = (x ^ y).bit_count()
            if not h:
                continue
            target = h - epsilon
            pieces = [(1 - epsilon) * ((x ^ y) >> i & 1) for i in range(5)]
            assert all(0 <= a <= target for a in pieces)
            assert 0 <= h - 1 <= target
            assert sum(pieces) + epsilon * (h - 1) == target
            checks += 1
    return checks


def dyadic_rectangles():
    # Exhaust both sides of the threshold, including equality and the last bin.
    checks = 0
    for cap, upper in product((1, 2, 3, 11), (1, 3, 4, 9)):
        threshold = Fraction(1, 2 * cap)
        bins = (2 * cap * upper).bit_length()
        levels = [threshold * 2**d for d in range(bins)]
        z_values = {Fraction(0), upper, threshold / 2}
        for level in levels:
            z_values.update((level, level - threshold / 3, min(upper, level + threshold / 3)))
        for z, v in product(z_values, (Fraction(i, 64) for i in range(65))):
            included = any(lo <= z < 2 * lo and v >= Fraction(1, 2**(d+1))
                           for d, lo in enumerate(levels))
            assert z * v < threshold or included
            assert not included or z * v >= threshold / 2
            checks += 1
    return checks


def pure_cube():
    checks = 0
    for subset in combinations(range(9), 3):
        a = sum(1 << i for i in subset)
        for b in range(512):
            deficit = 3 - (2 * (a & b).bit_count() - b.bit_count())
            assert deficit == (a ^ b).bit_count()
            mismatch = any((a >> i & 1) != (b >> i & 1) for i in range(9))
            assert mismatch == (deficit > 0)
            if not mismatch:
                assert b.bit_count() == 3
                for word in range(512):
                    j = (word & a).bit_count()
                    for s, t in product((0, 1), repeat=2):
                        direct = t * (1 - s) + (s - t) * j + j * (j - 1) // 2
                        column = loss(s + 1 - t + (word & b).bit_count())
                        assert direct == column >= 0
            checks += 1
    return checks


def mixtures():
    rows = entries = disjoint = single = 0
    for m in range(3, 9):
        n = 1 << m
        left = (1 << (m // 2)) - 1
        right = (n - 1) ^ left
        assert n - 1 == left | right and not (left & right)
        for a in range(n):
            # Integrate out uniform fillers. Each recipe has weight 1/(m+1).
            recipes = [(a, 0)] + [(0 if a >> i & 1 else 1 << i, 1) for i in range(m)]
            assert all(sum(f >> i & 1 for f, _ in recipes) == 1 for i in range(m))
            assert sum(pin for _, pin in recipes) == m
            fillers = [m - pin - f.bit_count() for f, pin in recipes]
            assert all(0 <= count <= m for count in fillers)
            assert sum(fillers) == m * (m - 1)
            rows += 1
            for b in range(n):
                j = (a & b).bit_count()
                amount = sum(loss((f & b).bit_count() + pin) for f, pin in recipes)
                assert amount == loss(j)
                pair = loss((a & b & left).bit_count()) * loss((a & b & right).bit_count())
                if j <= 1:
                    assert pair == 1 - j == amount
                entries += 1
                disjoint += j == 0
                single += j == 1
    assert disjoint == sum(3**m for m in range(3, 9))
    assert single == sum(m * 3**(m - 1) for m in range(3, 9))
    return rows, entries, disjoint, single


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are required.")
    normalization()
    five_cycle()
    print("Wire and tagged-sum checks passed, five-cycle rectangles verified.")
    print("Shifted entries", small_shifts())
    print("Threshold rectangle tests", dyadic_rectangles())
    print("Pure mask and cube vertex pairs", pure_cube())
    print("Mixture rows, entries, disjoint and single hits", *mixtures())
