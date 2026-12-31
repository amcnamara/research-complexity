"""Rational wall and finite-difference checks for one fixed three-bit fixture."""
from fractions import Fraction as Q
from itertools import combinations, product


# Coordinates are the first singles, their pair, last single, then its star.
q = (0, 0, 0, 1, 0, 0)
v = (1, 2, 4, 8, 16, 32)
w = (-8, 0, 0, 1, 0, 0)


def dot(a, x):
    return sum(b * y for b, y in zip(a, x, strict=True))


def add(a, t, b):
    return tuple(x + t * y for x, y in zip(a, b, strict=True))


def move(x, t):
    return add(x, t * dot(w, x), v)


def hinge(z):
    return max(z, 0)


def check():
    assert dot(w, v) == 0 and dot(w, q) == 1
    words = [(a, b, a*b, c, a*c, b*c) for a, b, c in product((0, 1), repeat=3)]
    walls = set()
    for a, b in combinations(words, 2):
        diff = add(a, -1, b)
        walls.add(tuple(Q(z, dot(diff, v)) for z in diff))
    assert len(walls) == 28
    values = {dot(a, q) for a in walls} | {Q(0)}
    gap = min(abs(x - y) for x, y in combinations(values, 2))
    scales = [j * gap / 8 for j in (-2, -1, 0, 1, 2)]
    shifted = set()
    for t in scales:
        for x in words + [q, v, w]:
            assert move(move(x, t), -t) == x
        if t:
            assert len({dot(a, move(q, t)) for a in words}) == 8
        for a in walls:
            b = add(a, t, w)
            assert dot(b, v) == 1 and dot(b, q) == dot(a, q) + t
            assert not t or dot(b, q) != 0
            assert dot(b, w) == dot(a, move(w, t))
            assert b not in shifted
            shifted.add(b)

    # y = z - f(z) v lies on just one normalized wall f. At y +/- h v
    # the value of any form g is g(z) - f(z) +/- h.
    z = tuple(1009**i for i in range(6))
    levels = {dot(a, z) for a in shifted}
    assert len(levels) == len(shifted)
    h = min(abs(x - y) for x, y in combinations(levels, 2)) / 3
    for x in levels:
        for y in levels:
            d = y - x
            bend = hinge(d+h) + hinge(d-h) - 2*hinge(d)
            assert bend == (h if x == y else 0)
    print(len(scales), "parameters,", len(shifted), "distinct walls,",
          len(levels)**2, "second differences")


if __name__ == "__main__":
    check()
