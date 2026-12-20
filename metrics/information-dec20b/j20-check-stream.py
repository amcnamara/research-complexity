"""Ill-conditioned three-state endpoint reader with exact rational weights."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

I = range(3)
u, z = (1, -1, 0), (1, 1, -2)
fair = (F(1, 3),)*3
last = (((F(1, 2), F(1, 2), 0), F(2, 3)), ((0, 0, 1), F(1, 3)))


def matrix(x, delta):
    return tuple(tuple(F(4+x*u[i], 24)+delta*z[i]*u[j] for j in I) for i in I)


def apply(v, mat):
    return tuple(sum(v[i]*mat[i][j] for i in I) for j in I)


def reader(word, delta):
    dist = {(fair, tuple(I)): F(1)}
    for t, x in enumerate(word):
        mat = matrix(x, delta)
        new = defaultdict(F)
        for (v, g), weight in dist.items():
            a = apply(v, mat)
            assert sum(a) == F(1, 2)
            if t+1 == len(word):
                for i, j in product(I, repeat=2):
                    new[g[i], j] += weight * v[i] * mat[i][j] * 2
                continue
            # Uniform posterior, split to two vertices at the penultimate layer.
            assert tuple(2*d for d in a) == fair
            vertices = last if t+2 == len(word) else ((fair, F(1)),)
            for pred in product(I, repeat=3):
                prob = prod(v[i]*mat[i][j]/a[j] for j, i in enumerate(pred))
                if prob:
                    for nxt, mass in vertices:
                        new[nxt, tuple(g[i] for i in pred)] += weight*prob*mass
        assert sum(new.values()) == 1
        dist = new
    return dist


def verify(b, delta):
    discrepancy = 0
    for word in product((-1, 1), repeat=b):
        observed = reader(word, delta)
        for i in I:
            row = tuple(F(int(i == j)) for j in I)
            for x in word:
                row = apply(row, matrix(x, delta))
            assert 2**b * sum(row)-1 == word[0]*F(u[i], 4) + word[1]*delta*z[i]
            for j in I:
                assert observed[i, j] == 2**b * row[j]/3
                discrepancy += abs(observed[i, j]-F(1, 9))
    assert discrepancy > 0
    print("length", b, "delta", delta, "joint cells", 9*2**b)


if __name__ == "__main__":
    for scale in (F(0), F(1, 32), F(1, 2**128)):
        for length in (2, 3):
            verify(length, scale)
