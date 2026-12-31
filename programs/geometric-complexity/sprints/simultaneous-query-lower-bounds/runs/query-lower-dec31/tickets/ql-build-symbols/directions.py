"""Exact controls for tests.md and limit.md. Python standard library."""

from fractions import Fraction as F
from itertools import combinations, product


def walsh(i, j):
    return (-1)**((i & j).bit_count())


def pair(x, y):
    return sum(a*b for a, b in zip(x, y))


def shear():
    u = 16
    frame = [tuple(F(i == j) for i in range(u)) for j in range(u)]
    frame += [tuple(F(walsh(i, j), 4) for i in range(u)) for j in range(u)]
    def actual(x):
        return tuple(x[i] + (0 if i%2 else x[i+1]) for i in range(u))
    def test(x):
        return tuple(x[i] - (x[i-1] if i%2 else 0) for i in range(u))
    for i, x in enumerate(frame):
        norm2 = pair(actual(x), actual(x))
        # The normalized primal and its reciprocally scaled test.
        assert norm2*pair(test(x), test(x)) <= 9
        assert pair(test(x), actual(x)) == 1
        for j, y in enumerate(frame):
            c = pair(test(x), actual(y))
            assert c == pair(x, y)
            if i != j:
                assert u*norm2*c*c <= 9*pair(actual(y), actual(y))
    for i in range(0, u, 2):
        assert pair(actual(frame[i]), actual(frame[i+1])) == 1
    print("sheared coordinate and Walsh bases, pair tests", len(frame)**2)


def rank(mat):
    rows = [list(row) for row in mat]
    r = 0
    for col in zip(*mat):
        # Pivot on the first remaining column, then discard that column.
        index = next((i for i, row in enumerate(rows) if row[0]), None)
        if index is not None:
            p = rows.pop(index)
            rows = [[p[0]*b - row[0]*a for a, b in zip(p, row)] for row in rows]
            r += 1
        rows = [row[1:] for row in rows]
    return r


def uncertainty():
    d = 8
    support = [tuple(i for i in range(d) if (mask >> i) & 1) for mask in range(1 << d)]
    positive = 0
    for I, outside in product(support, repeat=2):
        mat = [[walsh(i, j) for j in outside] for i in I]
        dim = len(I) - rank(mat)
        assert d*dim <= len(I)*(d - len(outside))
        positive += int(dim > 0)
    print("support pairs", len(support)**2, "positive intersections", positive)


def cauchy():
    n, tests = 7, 0
    for r in range(1, n+1):
        subsets = list(combinations(range(1, n+1), r))
        for I, J in product(subsets, repeat=2):
            assert rank([[F(1, i+j) for j in J] for i in I]) == r
            tests += 1
    print("Cauchy minors", tests)


if __name__ == "__main__":
    shear()
    uncertainty()
    cauchy()
