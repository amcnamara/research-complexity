"""Exact finite controls for pair.md. Run python3 -B pair.py."""
from fractions import Fraction as F
from itertools import product
from math import prod


def g(x, y):
    return 1+x*x+y*y+2*x*x*y*y


def local():
    grid = (1, 2, 4)
    mass = sum(g(x, y) for x, y in product(grid, repeat=2))
    assert mass == 1017
    for i in grid:
        j, k = (v for v in grid if v != i)
        c = tuple(F(s, (i-j)*(i-k)) for s in (j*k, -j-k, 1))
        assert max(map(abs, c)) <= 3
        for x in grid:
            assert sum(s*x**d for d, s in enumerate(c)) == int(x == i)
    assert 9*mass*F(1, 10**6) < F(1, 100)
    print("pair mass", mass, "interpolation and coefficient bound passed")


def chain(bits):
    a, b = 1, 0
    for t in bits:
        a, b = a+b, (a+2*b)*t*t
    return a+b


def grid_test(h):
    tiny = F(1, 2**(16*h))
    weights = {tiny: 2/((1-tiny)*(2-tiny)), F(1): -2*tiny/(1-tiny), F(2): tiny/(2-tiny)}
    for i in range(3):
        assert sum(w*t**i for t, w in weights.items()) == int(i == 0)
    sites = list(product((1, 2, 4), repeat=2))
    count = 0
    for word in product(sites, repeat=h):
        target = prod(g(x, y) for x, y in word)
        extrapolated = excess = 0
        for sep in product(weights, repeat=h-1):
            merged = [v for pair, z in zip(word, sep+(0,)) for v in (*pair, z)][:-1]
            p = chain(merged)
            assert target <= p <= target*prod(1+4*z*z for z in sep)
            term = p*prod(weights[z] for z in sep)
            extrapolated += term
            if any(z != tiny for z in sep):
                excess += abs(term)
            count += 1
        assert extrapolated == target
        assert excess <= 80*h*tiny*target
    assert 80*h*tiny <= F(1, 4*4**h)
    print("h", h, "positive grid checks", count)


def mul(u, v):
    a, b, c, d = u
    e, f, g0, q = v
    return (a*e-b*f-c*g0-d*q, a*f+b*e+c*q-d*g0,
            a*g0-b*q+c*e+d*f, a*q+b*g0-c*f+d*e)


def rank(rows):
    basis = {}
    for row in rows:
        row = list(map(F, row))
        for i, x in enumerate(row):
            if not x:
                continue
            if i not in basis:
                basis[i] = [a/x for a in row]
                break
            row = [a-x*b for a, b in zip(row, basis[i])]
    return len(basis)


def quaternion_test(k):
    # Three independent local evaluation vectors suffice to span every site.
    points = ((1, 1), (1, 2), (4, 4))
    factors = [(1-x*y, x+y, x*y, 0) for x, y in points]
    assert rank(factors) == 3
    for x, y in product((1, 2, 4), repeat=2):
        assert (1-x*y)**2 + (x+y)**2 + (x*y)**2 == g(x, y)
    rows = []
    for left in product(range(3), repeat=k):
        row = []
        for right in product(range(3), repeat=k):
            value = (1, 0, 0, 0)
            mass = 1
            for pair in zip(left, right):
                for j in pair:
                    value = mul(value, factors[j])
                    mass *= g(*points[j])
            assert sum(t*t for t in value) == mass
            row.extend(value)
        rows.append(row)
    print("h", 2*k, "alternating rank", rank(rows), "out of", len(rows))


if __name__ == "__main__":
    local()
    for blocks in (2, 3):
        grid_test(blocks)
    for half in (1, 2, 3):
        quaternion_test(half)
