"""Exact local checks of the odd block example, its quotient and lifted costs."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def rank(columns):
    pivots = {}
    for v in columns:
        for j in range(len(v)):
            x = v[j]
            if not x:
                continue
            if j not in pivots:
                pivots[j] = v
                break
            w = pivots[j]
            v = tuple(w[j]*a-x*b for a, b in zip(v, w))
            common = gcd(*v) or 1
            v = tuple(a//common for a in v)
    return len(pivots)


def words(d):
    return [(1,) + v for v in product((-1, 1), repeat=d-1)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def local(d):
    # Signed indicator coefficients on the odd characters are these
    # entries divided by N. They change basis without any rounding.
    odd = [s for t in range(1, d, 2) for s in combinations(range(d), t)]
    N = 2**(d-1)
    hadamard = [tuple(prod(x[i] for i in s) for s in odd) for x in words(d)]
    assert len(hadamard) == len(odd) == N
    assert all(dot(v, w) == (i == j)*N for i, v in enumerate(hadamard)
               for j, w in enumerate(hadamard))
    # Each layer sign change is a permutation on words. Restrictions
    # to any block of the d transformed requests have full rank.
    shifts = [tuple(1-2*(i == j) for i in range(d)) for j in range(d)]
    cube = set(product((-1, 1), repeat=d))
    def apply(x, y):
        return tuple(a*b for a, b in zip(x, y))
    for y in shifts:
        assert {apply(x, y) for x in cube} == cube
    for x in cube:
        assert rank([apply(x, y) for y in shifts]) == d


def graph():
    d, q = 4, 5
    u, N = d*q, 2**(d-1)
    edges = [tuple(q*i + (a*i*i + b*i + c) % q for i in range(d))
             for a, b, c in product(range(d), range(q), range(q))]
    M = len(edges)
    assert M*d == u*u and M*N <= u**3
    assert max(len(set(e).intersection(f)) for e, f in combinations(edges, 2)) == 2
    levels = defaultdict(list)
    for t, e in enumerate(edges, 1):
        for r in range(1, d, 2):
            for s in combinations(e, r):
                levels[s].append(t)
    assert all(len(levels[(i,)]) == u for i in range(u))
    assert all(len(ids) == 1 for s, ids in levels.items() if len(s) > 1)

    # Q applied to (1,t,...,t^(u-1)) is P(t) times the shorter column.
    # Rows encode P(z)*z^i. Its roots include c actual lines and k-c
    # other points, so these tests include kernels avoiding all the lines.
    for k, c in ((0, 0), (1, 0), (1, 1), (7, 3), (19, 0), (19, 19)):
        roots = list(range(1, c+1)) + list(range(-k+c, 0))
        def image(t):
            scale = prod(t-a for a in roots)
            return tuple(scale*t**j for j in range(u-k))
        dims = {s: rank(map(image, ids)) for s, ids in levels.items()}
        A = sum(dims.values())
        R = sum(n for s, n in dims.items() if len(s) != 1)
        assert A-R == u*(u-k)
        assert R == (M-c)*(N-d)
        assert M*N - A == N*c + u*k - d*c
        # The first u-k parallel classes give a new dictionary after
        # projection in the c=0 cases. Every vertex sees a basis there.
        if not c:
            for i in range(u):
                ids = [t for t in levels[(i,)] if t <= q*(u-k)]
                assert rank(map(image, ids)) == u-k
        print("k, killed, ranks, exact generating saving", k, c, A, R, Fraction(M*N-A, N))

    # One column, one antipodal indicator through a fixed vertex per
    # incident edge. Its unique triple coefficients span every output.
    at_zero = levels[(0,)]
    triples = [edges[t-1][1:] for t in at_zero]
    assert all(levels[s] == [t] for t, s in zip(at_zero, triples))
    assert rank([tuple(t**j for j in range(u)) for t in at_zero]) == u

    # Data chosen in the independent incidence coordinates. Verify the
    # actual signed lookup on all 2^d patterns of every tile separately.
    for t, e in enumerate(edges, 1):
        data = tuple((t+1)*(i-3) for i in e)
        D = {z: dot(z, data) for z in words(d)}
        for x in product((-1, 1), repeat=d):
            assert x[0]*D[tuple(x[0]*xi for xi in x)] == dot(x, data)
    print("u, blocks, linear dimension, storage", u, M, u*u, M*N)


def moments():
    # All 2^10 words on two 6-blocks with overlap two. Some supports
    # saturate the factor four. Check the flip path on an odd function.
    edges = (tuple(range(6)), tuple(range(4, 10)))
    cube = list(product((-1, 1), repeat=10))
    def value(x, edge):
        return x[edge[0]] if all(x[i] == x[edge[0]] for i in edge) else 0
    indicators = [{x for x in cube if all(x[i] == 1 for i in e)} for e in edges]
    a, b = indicators
    assert len(a & b)*len(cube) == 4*len(a)*len(b)
    for e in edges:
        mass = sum(value(x, e) != 0 for x in cube)
        flip = sum(value(x, e) != value(x[:i]+(-x[i],)+x[i+1:], e)
                   for i in e for x in cube)
        assert 0 < mass <= flip
    # Size arithmetic only. No construction of the large incidence arrays.
    for q in (2**61-1, 2**89-1, 2**127-1):
        d = 4
        while 8*2**(d+1) <= (d+2)**2*q:
            d += 2
        u, N = q*d, 2**(d-1)
        assert d >= 64 and 8*N <= u*d < 32*N
        assert 6*N*Fraction(1, d) < u
        assert (u*u//d)*N <= u**3//8
        print("size bits, d", q.bit_length(), d)


if __name__ == "__main__":
    for d in (4, 6, 8):
        local(d)
    graph()
    moments()
