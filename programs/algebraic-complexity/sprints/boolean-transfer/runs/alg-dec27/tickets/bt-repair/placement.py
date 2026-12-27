"""Exact finite checks for the transfer and the projection bounds."""

from fractions import Fraction as F
from itertools import product
from math import ceil

from cutoff import dot, graph_words


def paired():
    for p in range(1, 1001):
        m = 4*p//3
        assert p <= m and m + (m+1)//2 <= 2*p
        assert m*p <= 4*p*(m-p+1)
    for c, d in product(map(F, range(-4, 5)), repeat=2):
        for spare in (F(0), F(1, 7)):
            b = 3*(abs(c)+abs(d)) + spare
            h = (b-c-d)/4
            weights = c+h, d+h, 2*h
            assert min(weights) >= 0 and sum(weights) == b
            for x, y in product((F(-1), F(-2, 5), F(0), F(1)), repeat=2):
                gen = 1+x, 1+y, 1-(x+y)/2
                assert min(gen) >= 0
                assert dot(weights, gen) == b + c*x + d*y
    print("Column pairing and cardinalities through rank 1000 passed")


def embedding(delta, eps):
    # Independent of the graph example. The 4 x 4 signed array has
    # an identity block and is a product through a two-dimensional space.
    p = 2
    a = [(1, 0), (0, 1), (F(3, 5), F(-4, 5)), (F(-4, 5), F(3, 5))]
    b = [(1, 0), (0, 1), (F(-3, 5), F(4, 5)), (F(-3, 5), F(-4, 5))]
    e = [[delta*dot(x, y) for y in b] for x in a]
    assert max(abs(v) for row in e for v in row) == delta
    # sqrt(2p)=2. A small error can use the defining bit alone.
    h = 0 if 2*delta <= 1-eps else ceil(2*delta)
    offset = h if h else 1-eps
    n = h+3
    for sign in (1, -1):
        for i, j in product(range(2**(n-1)), repeat=2):
            idx, jdx = i % 4, j % 4
            l, r = int(i//4 == 2**h - 1), int(j//4 == 0)
            terms = [1-eps if h else 0]
            for k in range(n-1):
                f, g = (i >> k) & 1, 1-((j >> k) & 1)
                terms.append((1-f)*(1-g))
                terms.extend(((f-l)*g, l*(g-r)) if k >= 2 else (f*g,))
            # Select all 2p columns. Split extra budget between both
            # signs of the first one. Coefficients use only j and sign.
            for col, s in product(range(2*p), (-1, 1)):
                weight = int(col == jdx and s == -sign)
                if col == 0:
                    weight += (offset/delta-1)/2
                terms.append(l*(delta+s*e[idx][col]) * (r*weight))
            assert min(terms) >= 0 and len(terms) == 2*n-1+h+4*p
            err = sign*l*r*e[idx][jdx]
            assert sum(terms) + err == 1 + (i ^ j).bit_count() - eps
    print(f"All pairs with h={h} reserved bits and both signs passed")


def body():
    q, d, p = 5, 2, 26
    words = graph_words(q, d, p)
    # Anchor support at any omitted graph is d. Even independent
    # sign changes on a selected graph give support at most d.
    for x in words[::2]:
        support = [i for i, a in enumerate(x) if a]
        assert len(support) == q
        for y in words[1::2]:
            for s in product((-1, 1), repeat=q):
                val = sum(y[i]*z for i, z in zip(support, s, strict=True))
                assert abs(val) <= d
    print("Coordinate sign changes on selected graphs passed")


if __name__ == "__main__":
    paired()
    embedding(F(1, 8), F(1, 4))
    embedding(F(2, 5), F(1))
    embedding(F(5, 4), F(2, 3))
    body()
