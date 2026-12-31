"""Exact small tests for masks.md. Finite examples only."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def reduce_rows(a):
    rows = [list(map(F, row)) for row in a]
    l = 0
    for j in range(len(rows[0]) if rows else 0):
        i = next((i for i in range(l, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[l], rows[i] = rows[i], rows[l]
        rows[l] = [v/rows[l][j] for v in rows[l]]
        for k in range(len(rows)):
            if k != l and rows[k][j]:
                t = rows[k][j]
                rows[k] = [u-t*v for u, v in zip(rows[k], rows[l])]
        l += 1
        if l == len(rows):
            break
    return l, rows


def rank(a):
    return reduce_rows(a)[0]


def inverse(a):
    n = len(a)
    l, rows = reduce_rows([row + [int(i == j) for j in range(n)]
                           for i, row in enumerate(a)])
    assert l == n
    assert all(r[:n] == [int(i == j) for j in range(n)] for i, r in enumerate(rows))
    return [row[n:] for row in rows]


def bits(q):
    return list(product(range(2), repeat=q))


def blocks(q, m):
    rng = Random(17290 + 100*q + m)
    out = {}
    for v in bits(q):
        labels = [(a, p) for a in bits(q) if a != v for p in range(m)]
        n = len(labels)
        B = [[F(i == j) + F(rng.randrange(1, 10000), 10**9)
              for j in range(n)] for i in range(n)]
        inv = inverse(B)
        h = [sum(x != y for x, y in zip(a, v)) for a, p in labels]
        assert all(dot(row, h) > 0 for row in inv)
        out[v] = (labels, B, inv)
    return out


def mixed(q, m):
    system = blocks(q, m)
    minors = tests = 0
    for i in range(q):
        cols = []
        for v, (labels, B, inv) in system.items():
            M = [[(v[i]-a[i]) * int(p == j) for j in range(m)] for a, p in labels]
            W = [[dot(row, col) for col in zip(*M)] for row in inv]
            for k, row in enumerate(B):
                for j, col in enumerate(zip(*W)):
                    assert -dot(row, col) == -M[k][j]
                    tests += 1
            cols += W
        for chosen in combinations(cols, m):
            assert rank(chosen) == m
            minors += 1
    return minors, tests


def control():
    # a binary selector and two free bits. Contrast the forced continuation
    # across its two slices with an affine function of the endpoint.
    def forced(v, b, i):
        return F(v[i] - b, 1+v[0]) if b != v[i] else 0

    for j in (1, 2):
        for b in (0, 1):
            rows = [[1, *v, forced(v, b, j)] for v in bits(3)]
            assert rank(rows) == 5
            assert rank([row for row in rows if row[1] == 0]) == 3
    return 4


def restrictions():
    # On one block of two bits, all indicators are affine on X iff the
    # pair product is affine. Test all nonempty restrictions of 3 bits.
    cube = bits(3)
    tests = 0
    for chosen in range(1, 1 << len(cube)):
        X = [v for k, v in enumerate(cube) if chosen & (1 << k)]
        r = rank([[1, *v] for v in X])
        affine = rank([[1, *v, v[0]*v[1]] for v in X]) == r
        if affine:
            assert len(X) <= 3*2
        tests += 1
    return tests


if __name__ == "__main__":
    print("spark minors and mixed coordinates", [mixed(2, m) for m in (2, 3)])
    print(control(), "control signals,", restrictions(), "nonempty restrictions")
