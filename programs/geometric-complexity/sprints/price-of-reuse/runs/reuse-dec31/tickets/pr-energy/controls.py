"""Exact algebra controls for the energy test. The arrays alone are not legal switches."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def kernel(a):
    return [[min(F(1), F(a[i][j] * a[j][i], a[i][i] * a[j][j]))
             for j in range(len(a))] for i in range(len(a))]


def energy(k, x):
    assert sum(x) == 1 and min(x) >= 0
    return sum(t * u * entry for t, row in zip(x, k) for u, entry in zip(x, row))


def arrays():
    for size in range(2, 17):
        x = [F(1, size)] * size
        for off in (1, 0, F(1, size)):
            a = [[1 if i == j else off for j in range(size)] for i in range(size)]
            assert energy(kernel(a), x) == F(1, size) + (1 - F(1, size)) * off**2
        a = [[int(i == j or i == 0 or j == 0) for j in range(size + 1)]
             for i in range(size + 1)]
        k = kernel(a)
        assert all(z == 1 for z in k[0])  # stops the insertion rule
        assert energy(k, [0] + x) == F(1, size)
        assert energy(k, [F(1, size + 1)] * (size + 1)) == F(3 * size + 1, (size + 1)**2)
        eps = F(1, size)
        cycle = [[(1, eps, 1 / eps)[(j - i) % 3] for j in range(3)] for i in range(3)]
        assert energy(kernel(cycle), [F(1, 3)] * 3) == 1
    print("15 sizes, ones, identity, small crosses, hub, directed cycle")


def metric():
    # Every multiset of four nonconstant directed edges of the three-bit cube.
    edges = [(i, j) for i, j in product(range(8), repeat=2) if i != j]
    lengths = [(i ^ j).bit_count() for i, j in edges]

    def large(u, v):
        a, b = edges[u]
        c, d = edges[v]
        return lengths[u] * lengths[v] <= 24 * (a ^ d).bit_count() * (b ^ c).bit_count()

    table = [[large(i, j) for i in range(len(edges))] for j in range(len(edges))]
    count = 0
    for a, b, c, d in combinations_with_replacement(range(len(edges)), 4):
        assert (table[a][b] or table[a][c] or table[a][d]
                or table[b][c] or table[b][d] or table[c][d])
        count += 1
    tri = [edges.index(e) for e in [(0, 1), (1, 2), (2, 0)]]
    assert not any(table[i][j] for i, j in product(tri, repeat=2) if i != j)
    print(count, "four-edge multisets and the sharp three-edge exception")


if __name__ == "__main__":
    arrays()
    metric()
