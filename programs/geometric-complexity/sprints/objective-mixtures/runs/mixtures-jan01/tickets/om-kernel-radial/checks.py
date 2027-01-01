"""Finite identities for the fixed common-winner mixture, using integers and fractions."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import comb


def count_checks():
    total = 0
    for d in range(1, 6):
        for bits in product((0, 1), repeat=d):
            m = sum(bits)
            for order in permutations(range(d)):
                for e in range(d):
                    earlier = set(order[: order.index(e)])
                    predicted = len(earlier) < m
                    if predicted == bits[e]:
                        continue
                    if predicted:
                        strict = sum(b and i not in earlier for i, b in enumerate(bits))
                        extra = sum(not b and i in earlier for i, b in enumerate(bits))
                        assert strict - extra == m - len(earlier) > 0
                    else:
                        strict = sum(not b and i in earlier for i, b in enumerate(bits))
                        extra = sum(b and i not in earlier and i != e for i, b in enumerate(bits))
                        assert strict - extra == len(earlier) - m + 1 > 0
                    total += 1
    return total


masks = ({0, 1, 3}, {0, 2, 4}, {1, 2, 5})
all_masks = tuple(map(set, combinations(range(9), 3)))
anchors = (0, 1, 2)
types = tuple(product((0, 1), repeat=3))


def determinant_row(z):
    a, b, c = z
    return a + b - c, a - b + c, -a + b + c


def residual(i, z, positions, mask):
    r = sum(c * (j in mask) for c, j in zip(determinant_row(z), positions))
    return (2 * (i in mask) - r) ** 2


def distance(mask):
    return int((6 in mask) != (7 in mask))


def centered_checks():
    tests = wrong = 0
    h = F(comb(3, 2), comb(9, 2))
    base = sum(map(distance, all_masks))
    assert F(base, len(all_masks)) == 2 * (9 - 3) * h / (3 - 1)
    for i in range(9):
        actual = tuple(int(i in mask) for mask in masks)
        for z in types:
            for pos in (anchors, (0, 1, 5), (4, 1, None)):
                scale = F(sum(residual(i, z, pos, m) for m in all_masks), base)
                values = [residual(i, z, pos, m) - scale * distance(m) for m in all_masks]
                assert sum(values) == 0
                for tiny in (F(1), F(1, 71), F(1, 10**50)):
                    weights = (1, tiny, tiny * tiny)
                    corrected = total = 0
                    for a, m in zip(weights, masks):
                        value = residual(i, z, pos, m) - scale * distance(m)
                        total += a * value
                        x, y = [sum(c * (j in m) for c, j in zip(determinant_row(z), loc))
                                for loc in (anchors, pos)]
                        correction = (x - y) * (x + y - 4 * (i in m))
                        corrected += a * (value + correction)
                        assert value + correction == residual(i, z, anchors, m)
                    assert (corrected == 0) == (z == actual)
                    if z != actual:
                        assert corrected > 0
                        wrong += 1
                    if pos == anchors:
                        assert corrected == total
                    tests += 1
    return tests, wrong


def integer_checks():
    count = 0
    for mask in masks:
        b = tuple(int(j in mask) for j in anchors)
        for j in range(9):
            actual = tuple(int(j in m) for m in masks)
            dot = sum(c * t for c, t in zip(determinant_row(actual), b))
            assert dot == 2 * (j in mask)
        for s, t in product((0, 1), repeat=2):
            for size in range(10):
                for v in combinations(range(9), size):
                    j = sum(h in mask for h in v)
                    direct = 2 * (t * (1 - s) + (s - t) * j + comb(j, 2))
                    for z in range(10):
                        proxy = (s - t + z) * (s - t + z - 1)
                        assert proxy >= 0 and direct >= 0
                        assert direct == proxy + (j - z) * (2 * (s - t) + j + z - 1)
                        count += 1
    return count


if __name__ == "__main__":
    print("wrong positions", count_checks())
    print("residuals and strict errors", centered_checks())
    print("integer corrections", integer_checks())
