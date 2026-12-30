"""Exhaust the small flag faces and replay the finite quadratic slack test."""

from itertools import product
from fractions import Fraction


def words(k):
    return product((0, 1), repeat=k)


def penalty(x, h, y, z):
    return sum(t * t - t * h for t in x) + sum(
        (b - c * h) ** 2 for b, c in zip(y, z, strict=True)
    )


def test_binary(t, d):
    columns = covered = rows = 0
    for z in words(d):
        preimages = set()
        for x in words(t):
            for h in range(2):
                for y in words(d):
                    loss = penalty(x, h, y, z)
                    assert loss >= 0
                    columns += 1
                    if loss == 0:
                        assert (h == 1 and y == z) or not any(x + (h,) + y)
                        preimages.add(x)
                        covered += 1
        assert len(preimages) == 2**t
        for mask in words(d):
            size = sum(i * j for i, j in zip(mask, z, strict=True))
            slack = (size - 1) ** 2
            if size == 1:
                assert slack == 0
            if size == 0:
                assert slack > 0
            rows += 1
    return columns, covered, rows


def test_subsidy(d):
    # Entries multiplied by two. Flag equals two, every copy equals one.
    count = 0
    for z in words(d):
        for x in ((1, 1, 0), (1, 0, 1), (0, 1, 1)):
            v = x + (1,) * (d - 2)
            assert penalty(v, 2, (1,) * d, z) == 0
            assert any(w * w < 2 * w for w in v)
            count += 1
    return count


def q(xx, xy, yy, x, y):
    return xx * x * x + 2 * xy * x * y + yy * y * y


def test_polar():
    cases = null = 0
    for xx, xy, yy in product(range(7), range(-6, 7), range(7)):
        if min(q(xx, xy, yy, x, y) for x, y in product(range(-2, 3), repeat=2)) < 0:
            continue
        cases += 1
        if xx == 0 and yy > 0:
            assert q(xx, xy, yy, 1, -1) > 0
            null += 1
        if xx == yy == 0:
            assert xy == 0
        if xx == xy:
            assert xx <= yy
    # Positive on the finite grid, indefinite on real arguments.
    assert min(q(20, 29, 40, x, y) for x, y in product(range(-2, 3), repeat=2)) == 0
    assert q(20, 29, 40, Fraction(29, 20), -1) < 0
    # Radius one permits a second null direction even when the flag is positive.
    assert min(q(0, 1, 2, x, y) for x, y in product(range(-1, 2), repeat=2)) == 0
    assert q(0, 1, 2, 1, -1) == 0 and q(0, 1, 2, 2, -1) < 0
    return cases, null


def test_root():
    # A translated extreme point on the root face, represented by one square.
    cases = 0
    for word in product(range(-2, 3), repeat=3):
        root = 2 * sum(word)
        for w in product(range(-2, 3), repeat=3):
            dot = sum(a * b for a, b in zip(word, w, strict=True))
            plus = root - sum((2 + a) * b for a, b in zip(w, word, strict=True))
            minus = root - sum((2 - a) * b for a, b in zip(w, word, strict=True))
            assert plus * plus + minus * minus == 2 * dot * dot
            cases += 1
    return cases


if __name__ == "__main__":
    print("binary columns, winners, test entries", test_binary(3, 5))
    print("cancelled penalties without dominance", test_subsidy(8))
    print("grid-positive forms, null first diagonal and positive flag", test_polar())
    print("root tests", test_root())
