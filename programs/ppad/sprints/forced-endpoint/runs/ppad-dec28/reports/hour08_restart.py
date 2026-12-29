"""Check local cardinality inequalities and the four-arm obstruction.

Only the count of survivors is tested. No board or labeller is an input.
"""

from fractions import Fraction
from itertools import permutations


def certificate():
    a, b = 1377, 2000
    assert 2 * a >= b
    for k in (2, 3, 4):
        assert a ** (k - 1) * (b + (k - 1) * a) >= b**k
    assert 128 * a**13 < b**13
    # For fixed (initial, live, j) it suffices to check the largest
    # possible final class. Check no-restart and early-restart separately.
    restarts = [0] * 4
    misses = [0] * 4
    for initial in range(1, 513):
        for j in range(4):
            for live in ([initial] if j == 0 else range(1, initial + 1)):
                if j and b**j * live <= a**j * initial:
                    assert 2 ** (7 * j) * live**13 <= initial**13
                    restarts[j] += 1
                    continue
                final = initial // 2
                if j:
                    final = min(final, live, (initial - live) // j)
                assert b ** (j + 1) * final <= a ** (j + 1) * initial
                assert 2 ** (7 * (j + 1)) * final**13 <= initial**13
                misses[j] += 1
    print("Agreement restarts", restarts, "mismatch bounds", misses)


def star():
    # Coordinates are S,E,N,W, counted positively towards the centre.
    # One external unit enters the south neighbour. Other inflows vanish.
    prediction = (1, 0, 0, 0)
    weight = 11229
    size = 50000
    counts = {prediction: size - 4 * weight}
    for arm in range(4):
        row = list(prediction)
        row[arm] -= 1
        counts[tuple(row)] = weight
    for row in counts:
        charges = [sum(row)] + [prediction[i] - row[i] for i in range(4)]
        assert sorted(charges) == [0, 0, 0, 0, 1]
    proposed = Fraction(1721, 2500)
    upper = Fraction(1377, 2000)
    assert proposed**3 * (1 + 3 * proposed) < 1 < upper**3 * (1 + 3 * upper)
    for order in permutations(range(4)):
        for j in range(4):
            mass = sum(c for row, c in counts.items()
                       if all(row[i] == prediction[i] for i in order[:j]))
            assert mass == size - j * weight
            if j:
                assert mass > size * proposed**j
        assert weight > size * proposed**4
    print("All 24 orders, four mismatches of mass", weight, "each out of", size)


if __name__ == "__main__":
    certificate()
    star()
