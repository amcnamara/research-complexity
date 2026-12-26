"""Small exact controls for the endpoint and face bounds. No circuit search."""
from fractions import Fraction
from itertools import product
from math import comb


def ends(rows, width):
    # Each pair has port masks 1 and 2.
    full = (1 << (2 * rows * width)) - 1
    pos = [sum(port << (2 * (i * width + j)) for j, port in enumerate(ports))
           for i in range(rows) for ports in product((1, 2), repeat=width)]
    neg = [full ^ sum(3 << (2 * (i * width + j)) for i, j in enumerate(holes))
           for holes in product(range(width), repeat=rows)]
    return full, pos, neg


def masks(words):
    found = set()
    for x in words:
        v = x
        while v:
            found.add(v)
            v = (v - 1) & x
    return found | {0}


def check_endpoints(rows, width):
    full, pos, neg = ends(rows, width)
    total = 0
    for good, bad, floor in (
        (pos, neg, width ** (rows - 1)),
        ([full ^ x for x in neg], [full ^ x for x in pos], 2 ** width),
    ):
        for rule in masks(good):
            if sum(rule & x == rule for x in good) >= 2:
                assert sum(rule & x == rule for x in bad) >= floor
            total += 1
    return total


def row_bound(w):
    # A row has one uniform hole. Every other pair has one fair port.
    total = 0
    for face in product((-1, 0, 1), repeat=2*w):
        touched = 0
        holes = 0
        mass = Fraction(0)
        for j in range(w):
            a, b = face[2*j:2*j+2]
            touched += (a, b) != (-1, -1)
            holes += (a, b) == (0, 0)
        for hole in range(w):
            p = Fraction(1, w)
            for j in range(w):
                a, b = face[2*j:2*j+2]
                patterns = ((0, 0),) if j == hole else ((1, 0), (0, 1))
                p *= Fraction(sum(a in (-1, x) and b in (-1, y)
                                  for x, y in patterns), len(patterns))
            mass += p
        assert mass <= Fraction(1, 2 ** max(0, touched - 1))
        if holes:
            assert mass <= Fraction(1, w)
        total += 1
    return total


def scales():
    for q in range(4, 13):
        m = 2 ** q
        b = m * q
        n = 2 * q ** m
        big = (n // 2) - m * b
        assert big >= b
        assert min(2 ** (b // 2), (b // 2) ** (m // 2 - 1)) >= 2 ** (b // 4)
        assert b ** (m // 2) >= 2 ** (b // 4)
        assert comb(b, m) * 2 ** m <= (n // 2) ** 3
        assert (2 * b) ** m * 2 * big <= (m + 1) ** m * n ** 3
    return 9


if __name__ == "__main__":
    tests = sum(check_endpoints(r, h) for r in range(2, 5) for h in range(2, 5))
    faces = sum(row_bound(w) for w in range(1, 5))
    print(f"{tests} relevant rule masks, {faces} row faces, {scales()} scales")
