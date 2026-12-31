"""Exact checks for the sum-preserving test, using only the standard library."""

from collections import Counter
from fractions import Fraction as Fr
from itertools import product
from math import prod


def law(q, m):
    points = list(product(range(q), repeat=m))
    point_mass = Fr(1, len(points))
    quad = Counter()
    for a, b in product(points, repeat=2):
        s = tuple(i+j for i, j in zip(a, b))
        choices = [range(max(0, z-q+1), min(z+1, q)) for z in s]
        scale = point_mass**2 / prod(map(len, choices))
        for c in product(*choices):
            d = tuple(z-i for z, i in zip(s, c))
            quad[a, b, c, d] = scale
    for coordinate in range(4):
        marginal = Counter()
        for quadruple, p in quad.items():
            marginal[quadruple[coordinate]] += p
        assert all(marginal[x] == point_mass for x in points)
    return quad


def rejection(quad, f):
    return sum(p for (a, b, c, d), p in quad.items()
               if f(a) + f(b) != f(c) + f(d))


def exchange(q, m, f):
    words = list(product(range(q), repeat=m))
    failures = 0
    for a, b in product(words, repeat=2):
        for swap in product(range(2), repeat=m):
            c = tuple((a[i], b[i])[z] for i, z in enumerate(swap))
            d = tuple((b[i], a[i])[z] for i, z in enumerate(swap))
            failures += (f(a) + f(b) != f(c) + f(d))
    return Fr(failures, len(words)**2 * 2**m)


def check_interval():
    q = 5
    quad = law(q, 1)
    tested = 0
    for values in product((-1, 0, 1), repeat=q):
        eps = rejection(quad, lambda x: values[x[0]])
        first = {v-u for u, v in zip(values, values[1:])}
        assert (eps == 0) == (len(first) == 1)
        excess = Fr()
        for h in range(q//2+1):
            differences = Counter(v-u for u, v in zip(values, values[h:]))
            excess += 1 - Fr(max(differences.values()), q-h)
        assert excess <= 4*eps*q
        tested += 1
    print("interval checked", tested, "ternary-valued functions")


def check_swaps():
    q, m = 3, 2
    quad = law(q, m)
    words = list(product(range(q), repeat=m))
    for values in product((0, 1), repeat=q**m):
        test = dict(zip(words, values)).__getitem__
        assert exchange(q, m, test) <= 2*rejection(quad, test)
    square = lambda x: x[0]**2
    assert exchange(q, m, square) == 0
    p = rejection(quad, square)
    assert p > 0
    nonlinear = lambda x: x[0]**2 - x[1]**2
    assert exchange(q, m, nonlinear) == 0
    delta = rejection(quad, nonlinear)
    any_failure = 1 - (1-p)**2
    assert any_failure/2 <= delta < any_failure
    print("swaps checked", 2**(q**m), "Boolean functions")
    print("square", p, "either coordinate", any_failure, "difference", delta)


if __name__ == "__main__":
    check_interval()
    check_swaps()
