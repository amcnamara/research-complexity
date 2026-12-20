"""Exact controls for the two finite replacements. Python 3.13, standard library."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def features(x):
    return (1, *x, *(a*b for a, b in combinations(x, 2)))


def total(rows):
    return tuple(map(sum, zip(*rows)))


def det(rows):
    a = [list(map(F, row)) for row in rows]
    out = 1
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        a[i], a[j] = a[j], a[i]
        out *= a[i][i] * (-1 if i != j else 1)
        for k in range(i+1, len(a)):
            t = a[k][i] / a[i][i]
            a[k] = [x-t*y for x, y in zip(a[k], a[i])]
    return out


def circuit(d):
    cols = [(x, (-1)**sum(x) * (1 if d == 3 else 1-sum(x)))
            for x in product(range(2), repeat=d)]
    cols = [(x, c) for x, c in cols if c]
    base = [features(x) for x, c in cols]
    minors = [(-1)**i * det(base[:i]+base[i+1:]) for i in range(len(base))]
    assert all(a and a == minors[0]*c for a, (_, c) in zip(minors, cols))
    u, v = [tuple(x for x, c in cols for _ in range(sign*c)) for sign in (1, -1)]
    assert total(map(features, u)) == total(map(features, v))
    return u, v


def panel(u, v):
    h = len(u)
    d = len(u[0])
    # Two signed scalar squares with large shared centers, different perturbations.
    for axis in (0, 1):
        for trial in range(23):
            base = [10**50 * (a+2)**(axis+1) for a in range(d)]
            maps = [[z+((a+5)*(i+3)+trial)**(axis+2) % 29 - 14
                     for a, z in enumerate(base)] for i in range(h)]
            change = [[b-a for a, b in zip(x, y)] for x, y in zip(u, v)]
            def dot(x, y):
                return sum(a*b for a, b in zip(x, y))
            eta = max(abs(dot(x, y)-dot(base, y)) for x in maps for y in change)
            delta = [sum(dot(maps[i], change[(i+j) % h]) for i in range(h))
                     for j in range(h)]
            assert sum(delta) == 0 and max(map(abs, delta)) <= h*eta
            def loss(z):
                return sum((z+j+t)**2-(z+j)**2 for j, t in enumerate(delta))
            assert loss(0) == loss((-1)**axis * 10**100)
            assert abs(loss(0)) <= 2*h*h*eta*(h-1)+h**3*eta**2
    print("length", h, "distinct", len(set(u)), len(set(v)), "axis checks", 46)


def parity():
    u, v = circuit(3)
    assert u[0] == (0, 0, 0) and abs(det(u[1:])) == 2
    # Include three exterior bits, arbitrary fields and every pair of visible bits.
    def columns(w):
        return total(features(sum(z, ()) + (1, 0, 1)) for z in permutations(w))
    assert columns(u) == columns(v)
    # Linear fields on all twelve bits concentrate the law on one ordering.
    for k in (1, 4, 16, 64):
        z = F(1, 2**k)
        def weights(w):
            return [z**sum(a != b for x, y in zip(u, s) for a, b in zip(x, y))
                    for s in permutations(w)]
        a, b = weights(u), weights(v)
        assert prod(a) == prod(b) and 24*min(a) <= sum(b) <= 24*z**4
        assert sum(a) >= 1 and sum(a) <= (1+z)**12
    print("parity index 2, moment checks", len(columns(u)), "concentration checks", 4)
    return u, v


if __name__ == "__main__":
    panel(*parity())
    panel(*circuit(4))
