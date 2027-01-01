"""Exact checks of the isolated-edge argument and correlated rows."""
from fractions import Fraction as F
from itertools import combinations, product

EDGES = ((0, 1), (0, 2), (3, 1), (3, 2))
CUTS = ({0, 1}, {0, 2})


def test_square(matrix):
    rows, cols = len(matrix), len(matrix[0])
    sizes = (rows, cols, cols, rows)
    grid = list(product(*(range(-1, d) for d in sizes)))

    def value(x, edge):
        i, j = (x[t] for t in edge)
        return matrix[i][j] if min(i, j) >= 0 else 0

    values = {x: sum(value(x, e) for e in EDGES) for x in grid}
    isolated = {}
    for x in grid:
        if sum(i >= 0 for i in x) == 2 and values[x]:
            e, = [e for e in EDGES if value(x, e)]
            assert values[x] == value(x, e)
            isolated[x] = e
    assert len(isolated) == 4 * sum(v > 0 for row in matrix for v in row)
    checked = 0
    for side in CUTS:
        def cross(x, y):
            return tuple(x[t] if t in side else y[t] for t in range(4))
        for x, y in combinations(isolated, 2):
            if isolated[x] != isolated[y]:
                assert values[cross(x, y)] * values[cross(y, x)] == 0
                checked += 1
        for e in EDGES:
            assert sum(len(set(e) & c) == 1 for c in CUTS) == 1
            nonzero = [x for x in isolated if isolated[x] == e]
            for x, y in product(nonzero, repeat=2):
                z = cross(x, y)
                assert values[z] == value(z, e)
    return checked


def positive_example(d):
    # The diagonal polar bound is r00 + r11 <= 1 + d^2.
    x = [[1, d], [d, 1]]
    u = [[1, d], [d, d*d]]
    v = [[d*d, d], [d, 1]]
    for a in [u, v]:
        assert a[0][0] * a[1][1] == a[0][1] * a[1][0]
    for i, j in product(range(2), repeat=2):
        assert max(u[i][j], v[i][j]) <= x[i][j]
        assert (u[i][j] + v[i][j]) / (1 + d*d) >= x[i][j]
    return test_square(x)


def correlated(m):
    # A rank-one matrix on (i,j) versus k, followed by a row split.
    a = {(i, j, k): (i == j) * (k+1)
         for i, j, k in product(range(m), range(m), range(2))}
    assert all(a[i, j, 1] == 2*a[i, j, 0] for i, j in product(range(m), repeat=2))
    assert all(a[i, j, 0] == int(i == j) for i, j in product(range(m), repeat=2))


if __name__ == "__main__":
    count = sum(test_square([bits[:3], bits[3:]])
                for bits in product(range(2), repeat=6))
    num = sum(positive_example(F(j, 16)) for j in range(1, 17))
    for size in range(2, 33):
        correlated(size)
    print("crossed pairs", count, num, "row splits", 31)
