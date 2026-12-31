"""Exact controls for the weighted Vandermonde copies and ternary gap."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def determinant(columns):
    if not columns:
        return 1
    return sum((-1)**j*c[0]*determinant([v[1:] for i, v in enumerate(columns) if i != j])
               for j, c in enumerate(columns))


def check(r, b):
    dim = r-1
    vectors = []
    for l in range(b):
        group = range(l*r+1, (l+1)*r+1)
        for v in group:
            w = F(1, prod(v-u for u in group if u != v))
            vectors.append(tuple(w*v**j for j in range(dim)))
    scale = max(abs(v) for c in vectors for v in c)
    vectors = [tuple(v/scale for v in c) for c in vectors]
    determinants = 0
    for cols in combinations(vectors, dim):
        assert determinant(cols)
        determinants += 1
    splits = 0
    for l in range(b):
        group = vectors[l*r:(l+1)*r]
        assert all(sum(coord) == 0 for coord in zip(*group))
        # Tiny label grid. Last label is the empty component, other labels are
        # the singleton/unit combinations, one per data index.
        values = [F(j+l+1, 3) for j in range(2*dim+1)]
        avg = sum(values)/len(values)
        for T in (F(0), F(1), F(10**12)):
            score = []
            for v in group:
                phi = [c for z in v for c in (z/2, z)] + [0]
                mean = sum(phi)/len(phi)
                t = [(T*avg+z+T*avg*(f-mean)/2)/(r*(1+T)) for f, z in zip(phi, values)]
                assert min(t) >= 0 and sum(t)/len(t) == avg/r
                score.append(t)
                splits += len(t)
            assert [sum(c) for c in zip(*score)] == [(T*avg+z)/(1+T) for z in values]
    return determinants, splits


def interval(a, b):
    # Closest point on the line (u/2,u) in sup norm.
    u = F(2*(a+b), 3)
    return max(abs(a-u/2), abs(b-u))


if __name__ == "__main__":
    for pair in product((-1, 0, 1), repeat=2):
        assert interval(*pair) >= F(1, 3) or pair == (0, 0)
    results = [check(r, 3) for r in (2, 3, 4, 5)]
    print("full minors and split slacks", tuple(map(sum, zip(*results))))
