"""Exhaustive small tests for shared deletions and the penalized moment."""
from fractions import Fraction as F
from itertools import product
from math import prod


def moment(n, a, q):
    """Integer numerators with row-dependent denominators cleared."""
    v, den = a.numerator, a.denominator
    t = den - v
    w = v * den**(q-1) - v**q
    words = range(1 << n)
    parts = []
    for row in words:
        terms = []
        for x in words:
            i = (row & x).bit_count()
            if i <= 1:
                k = x.bit_count()-i
                terms.append((x, (-1)**i * t**k * v**(n-row.bit_count()-k)))
        parts.append((w**row.bit_count(), terms))
    for family in range(1 << len(words)):
        total = 0
        for wt, terms in parts:
            out = sum(value for j, value in terms if family >> j & 1)
            total += wt * max(0, out)**q
        assert total <= den**(n*q)
    return 1 << len(words)


def exceptional(n, a):
    t = 1-a
    words = range(1 << n)
    cases = 0
    for x in words:
        common = a/t * a**(n-x.bit_count()) * t**x.bit_count() / (1+a)**n
        for row in words:
            hit = row & x
            if hit.bit_count() != 1:
                continue
            r = x ^ hit
            m = r.bit_count()
            p = a**row.bit_count() / (1+a)**n
            assert p * a**(n-row.bit_count()-m) * t**m == common
            cases += 1
    return cases


def joint():
    # Two endpoint lists and two certificate choices, two singleton classes.
    # Entries are arbitrary signed products. A fixed contact supplies both ends.
    ends = list(product((-1, 0, 1), repeat=2))
    checks = 0
    for coeff in product((1, 2, 3), repeat=4):
        for x in ends:
            poly = prod(1 - c*y for c in coeff for y in x)
            any_hit = any(c*y == 1 for c in coeff for y in x)
            assert (poly == 0) == any_hit
            if x == (0, 0):
                assert poly == 1
            checks += 1
    return checks


def clipped():
    checks = 0
    masks = list(product((0, 1), repeat=3))
    for z in product(range(-3, 4), repeat=3):
        if sum(z) != 1:
            continue
        y = tuple(max(c, 0) for c in z)
        for f in product(range(-2, 3), repeat=3):
            if sum(a*b for a, b in zip(f, y)) != 1:
                continue
            assert prod(1-sum(a*b*c for a, b, c in zip(f, z, mask))
                        for mask in masks) == 0
            checks += 1
    # The same constant-one functional cannot take value one on both.
    assert tuple(max(0, a) for a in (1, 0)) == (1, 0)
    assert tuple(max(0, a) for a in (2, -1)) == (2, 0)
    return checks


if __name__ == "__main__":
    print("clipped", clipped())
    print("moments", sum(moment(4, a, q) for a, q in ((F(1, 2), 2),
                                                         (F(3, 4), 4),
                                                         (F(4, 5), 8))))
    print("singleton weights", sum(exceptional(i, F(3, 4)) for i in range(1, 9)))
    print("products", joint())
