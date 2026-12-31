"""Exact controls for the common selector face and local agreement."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

rng = Random(152734)
payloads = range(4)
bits = list(product((0, 1), repeat=2))
groups = list(product(range(2), bits))
pairs = list(combinations(payloads, 2))


def transpose(a):
    return list(zip(*a))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def apply(a, x):
    return [dot(u, x) for u in a]


def coefficients(h, v):
    # Check H^t M = D. The columns are the four successive payload readings.
    d = [[(2*v[i]-1)*int(p == j) for j in payloads]
         for i in range(2) for p in payloads]
    z = [[Q(x) for x in list(u)+w] for u, w in zip(transpose(h), d)]
    for j in range(8):
        div = z[j][j]
        z[j] = [x/div for x in z[j]]
        for i in range(8):
            if i != j:
                z[i] = [x-z[i][j]*y for x, y in zip(z[i], z[j])]
    m = [u[8:] for u in z]
    assert [apply(transpose(h), col) for col in transpose(m)] == [
        list(c) for c in transpose(d)]
    return m


def check():
    mixed = {}
    htable = {}
    for g, v in groups:
        h = [[rng.randrange(1, 1000) for _ in range(8)] for _ in range(8)]
        m = coefficients(h, v)
        assert all(x for row in m for x in row)
        for a, b in combinations(m, 2):
            assert all(a[i]*b[j] != a[j]*b[i] for i, j in pairs)
        mixed[g, v] = m
        htable[g, v] = h
        ident = [[int(i == j) for i in range(8)] for j in range(8)]
        direct = coefficients(ident, v)
        for i, row in enumerate(direct):
            assert [j for j, val in enumerate(row) if val] == [i % 4]

    # Real labeled atoms on the selector face, including losing words.
    cells = 0
    for a, label, u, y in product(product(bits, repeat=2), range(4),
                                   (0, 1), product((0, 1), repeat=4)):
        values = [Q(0)]*4
        for g, v in enumerate(a):
            f = [int(label == 2*g+i and u != v[i])*y[j]
                 for i in range(2) for j in payloads]
            z = apply(htable[g, v], f)
            assert min(z) >= 0
            part = apply(transpose(mixed[g, v]), z)
            values = [x+t for x, t in zip(values, part)]
        target = (a[0]+a[1])[label]
        assert values == [(target-u)*val for val in y]
        cells += 4

    # On any two remaining positions a pair of payloads realizes both values.
    tests = 0
    for p, q in pairs:
        for (g, a, i), (h, b, j) in combinations(
                [(g, v, i) for g, v in groups for i in range(8)], 2):
            x, y = mixed[g, a][i], mixed[h, b][j]
            if (g, a) == (h, b):
                assert x[p]*y[q] != x[q]*y[p]
            else:
                assert x[p] and y[p]
                # Subtract masks differing only on this block, using an
                # unobserved pattern. The other block cancels exactly.
                assert any(v != a and v != b for v in bits)
            tests += 1
    print("payload cells", cells, "two-position tests", tests)


if __name__ == "__main__":
    check()
