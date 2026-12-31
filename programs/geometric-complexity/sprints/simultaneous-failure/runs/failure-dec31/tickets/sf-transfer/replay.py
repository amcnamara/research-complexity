"""Finite arithmetic checks for the loss obstruction. Standard library only."""

from fractions import Fraction
from itertools import combinations, permutations, product


def gaps(values):
    return sum(max(x - y, 0) for x, y in combinations(values, 2))


def signed_orders():
    levels = (3, 7, 11, 15)
    orders = [
        tuple(sorted(range(4), key=v.__getitem__))
        for v in (
            tuple(x * s for x, s in zip(perm, signs))
            for perm in permutations(levels)
            for signs in product((-1, 1), repeat=4)
        )
    ]
    count = 0
    for w in product(range(-2, 3), repeat=4):
        absolute = list(map(abs, w))
        h = sum(x * y for x, y in zip(levels, sorted(absolute)))
        assert h == 3 * sum(absolute) + 4 * sum(
            max(pair) for pair in combinations(absolute, 2)
        )
        for order, (perm, signs) in zip(
            orders, product(permutations(levels), product((-1, 1), repeat=4))
        ):
            loss = h - sum(x * y * s for x, y, s in zip(w, perm, signs))
            assert loss >= 4 * gaps([w[i] for i in order])
            count += 1
    return count


def cuts():
    count = 0
    for row in product((-3, -1, 0, 2, 5), repeat=6):
        levels = sorted(set(row))
        displaced = sum(abs(x - y) for x, y in zip(row, sorted(row)))
        area = inversions = 0
        for a, b in zip(levels, levels[1:]):
            low_count = sum(x <= a for x in row)
            k = sum(x > a for x in row[:low_count])
            assert k == sum(x <= a for x in row[low_count:])
            bad = sum(y <= a < x for x, y in combinations(row, 2))
            assert bad >= k * k
            area += 2 * (b - a) * k
            inversions += (b - a) * bad
        assert area == displaced and inversions == gaps(row)
        assert area**2 <= 4 * (levels[-1] - levels[0]) * inversions
        clipped = [min(1, max(-1, x)) for x in row]
        assert gaps(clipped) <= inversions
        count += 1
    return count


def toggles():
    # Selector j is on, with x,y toggled independently and two background bits.
    count = 0
    for u, e, v, r, t in product((0, 1), repeat=5):
        for a, c, d, b in product((-2, 0, 3), repeat=4):
            def score(x, y):
                # Include a selector slope and arbitrary interactions with the
                # background. The last term represents a change of primary price.
                return (-int((x, y) == (u, u ^ e))
                        + a * x * (r - v) + c * x * (t - 1)
                        + d * y * r + b * (v - t))

            slope = score(1, e) - score(0, e)
            assert slope == 1 - u + a * (r - v) + c * (t - 1)
            assert slope == (1 - u - a * v - c + Fraction(a + c, 2)
                             + a * Fraction(2 * r - 1, 2)
                             + c * Fraction(2 * t - 1, 2))
            lower = score(1, 0) - score(0, 0)
            upper = score(1, 1) - score(0, 1)
            assert upper - lower == 2 * e - 1
            count += 1
    return count


def interval():
    # Scaled by eight. Half-bit coefficients use a common denominator of two.
    count = 0
    for g in product(range(-3, 4), repeat=4):
        if max(map(abs, g)) <= 2:
            continue
        scores = [sum(x * y for x, y in zip(bits, g))
                  for bits in product((0, 1), repeat=4)]
        assert all(sum(low <= x <= low + 2 for x in scores) <= 8
                   for low in range(min(scores) - 2, max(scores) + 1))
        count += 1
    return count


if __name__ == "__main__":
    print("Signed orders", signed_orders())
    print("Weighted cuts", cuts())
    print("Mixed slopes", toggles())
    print("Interval counts", interval())
