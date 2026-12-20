"""Exact role covariance tests with the three tree matchings."""
from fractions import Fraction as F
from itertools import product


def psd(matrix):
    a = [r[:] for r in matrix]
    size = len(a)
    pivots = 0
    for i in range(size):
        d = a[i][i]
        assert d >= 0
        cols = [j for j in range(i+1, size) if a[i][j]]
        if not d:
            assert not cols
            continue
        pivots += 1
        for j, k in product(cols, repeat=2):
            a[j][k] -= F(a[i][j], d)*a[i][k]
    return pivots


def trial(m, depth, length):
    n = 2**(depth+1)-1
    idx = range(m)
    V = range(n)
    colors = [[] for _ in range(3)]
    parent_color = [-1]*n
    levels = [(j+1).bit_length()-1 for j in V]
    for u in range(n//2):
        available = sorted(set(range(3))-{parent_color[u]})
        for v, color in zip((2*u+1, 2*u+2), available[:2], strict=True):
            parent_color[v] = color
            colors[color].append((u, v))

    scale = length + 4*m+6
    gamma = F(4*m, scale)
    a = [F(max(0, length-level), scale) for level in levels]
    K = [[F(0)]*(m*n) for _ in range(m*n)]
    angles = {}
    for i, j in product(idx, repeat=2):
        for u in V:
            K[i*n+u][j*n+u] = a[u] + int(i == j and levels[u] <= length)*gamma
        if i <= j:
            angles[i, j] = colors[(i+j) % 3]
    for (i, j), matching in angles.items():
        for u, v in matching:
            if i == j and levels[u] == length:
                K[i*n+v][i*n+v] += gamma
            # P A Q = (a_u-a_v) (e_u+e_v)(e_u-e_v)^t / 4
            for x, y in product((u, v), repeat=2):
                sub = (a[u]-a[v])*(1 if y == u else -1)/4
                K[i*n+x][j*n+y] -= sub
                K[j*n+y][i*n+x] -= sub
    assert all(K[i][j] == K[j][i] for i, j in product(range(m*n), repeat=2))
    rank = psd(K)
    assert rank <= m*(2**(length+2)-1)
    for i in idx:
        residual = [[int(u == v)*(1-F(2, scale))-K[i*n+u][i*n+v]
                     for v in V] for u in V]
        psd(residual)
    cells = 0
    for (i, j), matching in angles.items():
        for (u, v), (r, s) in product(matching, repeat=2):
            assert sum(K[i*n+x][j*n+r]-K[i*n+x][j*n+s] for x in (u, v)) == 0
            cells += 1
        assert K[i*n][j*n] >= 1-F(8*m+12, scale)
    print(m, "roles", n, "vertices", rank, "shared rank", cells, "projected zeros")


if __name__ == "__main__":
    for args in ((2, 4, 3), (3, 5, 3), (4, 4, 2)):
        trial(*args)
