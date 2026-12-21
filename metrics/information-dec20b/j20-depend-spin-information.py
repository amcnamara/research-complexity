"""Exact finite checks for the entropy witness and angular precision filter."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random


def reduce_root(row):
    # Phi_48(z) = z^16 - z^8 + 1. All powers already folded mod 48.
    v = row.copy()
    for i in reversed(range(16, 48)):
        v[i-8] += v[i]
        v[i-16] -= v[i]
    return v[:16]


def circle():
    # One eigenvalue. Multiply all denominator factors in Z[z,u]/(z^48-1).
    polynomial = [[1]+[0]*47]
    for j in range(48):
        for p in (j, -j):
            polynomial.append([0]*48)
            for k in reversed(range(1, len(polynomial))):
                for i, entry in enumerate(polynomial[k-1]):
                    polynomial[k][(i+p) % 48] -= entry
    for k, row in enumerate(polynomial):
        assert reduce_root(row) == [{0: 1, 48: -2, 96: 1}.get(k, 0)]+[0]*15

    # Reciprocal coefficient from the two geometric series with weights
    # multiplied by 4*48 before reducing. Check through two complete periods.
    for k in range(96):
        total = [0]*48
        for j in range(48):
            for shift, value in ((0, 2), (2, -1), (-2, -1)):
                for offset, coeff in ((0, 2), (1, 1), (-1, 1)):
                    for a in range(k+1):
                        total[((shift+offset+2*a-k)*j) % 48] += value*coeff
        target = {0: 192, 1: 96, 45: -96, 46: -192}.get(k % 48, 0)
        assert reduce_root(total) == [target]+[0]*15
    return len(polynomial), 96


def tensor_check(seed):
    n = 6
    rng = Random(seed)
    terms = {e: rng.randint(-4, 4) for e in combinations(range(n), 3)}
    words = list(product((-1, 1), repeat=n))
    mass = {x: rng.randrange(1, 30) for x in words}
    z = sum(mass.values())

    def energy(x):
        return sum(c*prod(x[i] for i in e) for e, c in terms.items())

    def vector(x):
        output = [0]*n
        for e, c in terms.items():
            for i in e:
                output[i] += c*prod(x[j] for j in e if j != i)
        return output

    # Conditional sector laws from a nonproduct input.
    table = defaultdict(list)
    midpoint = cross = 0
    for x, y in product(words, repeat=2):
        mask = tuple(i for i in range(n) if x[i] == y[i])
        a = tuple((u+v)//2 for u, v in zip(x, y))
        b = tuple((u-v)//2 for u, v in zip(x, y))
        w = mass[x]*mass[y]
        f, g = energy(a), vector(b)
        h = sum(u*v for u, v in zip(a, g))
        assert 2*(f+h) == energy(x)+energy(y)
        midpoint += w*f
        cross += w*h
        table[mask].append((a, b, w, g))
    full = sum(mass[x]*energy(x) for x in words)
    meanprod = sum(sum(mass[x]*x[i] for x in words) *
                   sum(mass[x]*vector(x)[i] for x in words) for i in range(n))
    assert midpoint+cross == z*full
    assert 4*midpoint == z*full + meanprod
    parts = 0
    for mask, rows in table.items():
        for i in mask:
            counts = defaultdict(int)
            sums = defaultdict(int)
            for a, b, w, g in rows:
                for key in (a[:i], (a[:i], b)):
                    counts[key] += w
                    sums[key] += w*a[i]
            for a, b, w, g in rows:
                p, r = (Q(sums[key], counts[key]) for key in (a[:i], (a[:i], b)))
                parts += w*p*g[i] + w*(r-p)*g[i]
    assert parts == cross
    return len(table), len(words)**2


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    print("determinant and inverse coefficients", *circle())
    cases = [tensor_check(seed) for seed in range(4)]
    print("masks and pairs", *map(sum, zip(*cases)))
