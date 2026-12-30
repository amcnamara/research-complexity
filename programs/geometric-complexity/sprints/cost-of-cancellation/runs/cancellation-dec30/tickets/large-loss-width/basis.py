"""Rational checks on two small faces for the rank-matched ball argument."""

from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, lcm


def cut(x):
    return tuple(a ^ b for a, b in combinations(x, 2))


def sub(a, b):
    return tuple(u-v for u, v in zip(a, b))


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def columns(cols, v):
    return tuple(dot(row, v) for row in zip(*cols))


def basis(vertices):
    """Perform row operations on differences with identity columns attached."""
    d = len(vertices[0])
    chosen, pivots, rows = [], [], []
    for x in vertices[1:]:
        col = sub(x, vertices[0])
        v = list(col) + [0]*len(chosen) + [1]
        for i, row in zip(pivots, rows):
            a = v[i]
            if a:
                for j, z in enumerate(row):
                    v[j] -= a*z
        i = next((j for j in range(d) if v[j]), None)
        if i is None:
            continue
        new = [F(z, v[i]) for z in v]
        for row in rows:
            row.append(0)
            a = row[i]
            if a:
                for j, z in enumerate(new):
                    row[j] -= a*z
        chosen.append(col)
        pivots.append(i)
        rows.append(new)
    inverse = [tuple(row[d:]) for row in rows]
    q = lcm(*(z.denominator for row in inverse for z in row))
    g = [tuple(int(q*row[pivots.index(i)]) if i in pivots else 0 for i in range(d))
         for row in zip(*inverse)]
    return chosen, q, g


def check(vertices, rank, image, exception):
    target = {cut((0,) + x) for x in product((0, 1), repeat=4)}
    assert {image(x) for x in vertices} == target | exception
    d = len(vertices[0])
    bound = 16*(d+1)**(d+4)
    radius = F(1, 2*(d+1)*bound)
    eta = F(1, 128)
    mesh = 1 << (4*bound*128).bit_length()
    for shift in range(len(vertices)):
        seq = vertices[shift:] + vertices[:shift]
        cols, q, g = basis(seq)
        assert len(cols) == rank
        assert 1 <= q <= factorial(d)
        assert max(abs(v) for row in g for v in row) <= factorial(d)
        for i, row in enumerate(g):
            assert all(dot(row, col) == q*(i == j) for j, col in enumerate(cols))
        for x in seq[1:]:
            delta = sub(x, seq[0])
            vector = tuple(F(v, d) for v in delta)
            alpha = [dot(row, vector)/q for row in g]
            assert columns(cols, alpha) == vector
            rounded = [round(mesh*(1-eta/2)*a) for a in alpha]
            coeff = [F(a, mesh) for a in rounded]
            point = columns(cols, coeff)
            assert dot(point, point) <= 1
            err = sub(point, vector)
            assert dot(err, err) <= (eta/2)**2
            grid = columns(cols, rounded)
            y = [dot(row, grid) for row in g]
            assert columns(cols, y) == tuple(q*x for x in grid)
            weights = [F(1, rank+1) + radius*x for x in coeff]
            assert min(weights) > 0 and sum(weights) < 1
    return len(vertices)*(len(vertices)-1)


if __name__ == "__main__":
    words = [(0,) + x for x in product((0, 1), repeat=4)]
    guarded = [cut(x+(0,)) for x in words] + [cut((0, 0, 0, 0, 0, 1))]
    pairs = list(combinations(range(6), 2))

    def fractional(v):
        return tuple(v[pairs.index(pair)] + F(v[pairs.index((0, 5))], 2)
                     for pair in combinations(range(5), 2))

    print("guarded", check(guarded, 11, fractional, {(F(1, 2),)*10}))
    # Three panels with distinct permutations and signs. The first panel
    # supplies the representatives. Every logical cut edge occurs nine times.
    repeat = [cut(x + tuple(x[i] ^ (i % 2) for i in (3, 1, 4, 0, 2))
                  + tuple(x[i] ^ (i < 3) for i in (2, 0, 4, 3, 1))) for x in words]
    edges = list(combinations(range(15), 2))

    def representatives(v):
        return tuple(v[edges.index(pair)] for pair in combinations(range(5), 2))

    print("dispersed", check(repeat, 10, representatives, set()))
