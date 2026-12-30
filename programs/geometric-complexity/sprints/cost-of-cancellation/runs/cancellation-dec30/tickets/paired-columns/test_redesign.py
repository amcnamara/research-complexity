"""Finite controls for the grid folds, tangential shifts and coherent rows."""
from fractions import Fraction as F
from itertools import product


def pair(x, y, bits):
    # Carry the right derivative along with the value, resolving every tie
    # lexicographically. Derivatives are independent of a step-size choice.
    def sub(a, b, scale=1):
        return (a[0] - scale*b[0], a[1] - scale*b[1])

    def absolute(a):
        return max(a, (-a[0], -a[1]))

    for _ in range(bits + 1):
        before = y[0]
        z = x
        for i in reversed(range(bits)):
            z = absolute(sub(z, y, 2**i))
        v = min(z, absolute(sub(z, y)))
        x, y = max(y, v), min(y, v)
        assert 0 <= y[0] <= x[0] <= 2**bits and 2*y[0] <= before
    return y


def check_rays():
    tests = 0
    for bits in range(8):
        for x in range(1, 2**bits + 1):
            for y in range(x + 1):
                for sign in (-1, 1):
                    # A transverse perturbation of (x,y) while staying sorted.
                    # At an axis or the diagonal use reflection.
                    v = (x, 0)
                    w = (y, sign) if y else (0, 1)
                    val, slope = pair(max(v, w), min(v, w), bits)
                    assert val == 0 and slope > 0
                    tests += 1
    # A too-short fold stopping at 2y can leave the smaller integer unchanged.
    z, y = 2, 1
    assert min(z, abs(z-y)) == y
    print("one-sided slopes", tests)


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def mul(a, x):
    return tuple(a*z for z in x)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def check_absorption():
    # C is a pair of matching switches. The two retained labels have zero
    # first bit, so no winner of a positive first-bit price is retained.
    # Two relaxations force opposite tangential displacements.
    columns = [(0, 0), (0, 1)]
    original = list(product((0, 1), repeat=2))
    negative = list(product((-1, 1), repeat=2))
    size = 7
    facet = (size, 0)
    checks = 0
    for price, slack in product([(1, 0), (2, 0)], [F(0), F(1, 2)]):
        far = 1 + slack / price[0]
        tails = [(far, 6), (far, -6)]
        chosen = [mul(1/far, p) for p in tails]
        q, r = (1, -1), (2, -1)
        q_new = add(q, facet, *chosen)
        pos = [max(dot(price, x) for x in columns+[p]) for p in tails]
        q_support = max(dot(price, z) for z in negative) + dot(price, facet) + sum(pos)
        assert q_support - dot(price, q_new) == 2*slack
        for h in range(2):
            translated = add(facet, chosen[h], q, mul(-1, r))
            assert abs(translated[0]) == size and abs(translated[1]) < size
            assert not -1 <= add(q, chosen[h])[1] <= 2
            for x in columns:
                assert add(r, translated, x, chosen[1-h]) == add(x, q_new)
                assert x in original and dot(price, x) == 0
                checks += 1
    print("translated entries on overlapping rectangles", checks)


if __name__ == "__main__":
    check_rays()
    check_absorption()
