"""Exact controls for the projection, cut and joint linear example."""
from fractions import Fraction as F
from itertools import combinations, product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def residual(x, columns):
    basis = []
    for col in columns:
        w = tuple(map(F, col))
        for b in basis:
            c = dot(w, b) / dot(b, b)
            w = tuple(xi - c*yi for xi, yi in zip(w, b))
        if dot(w, w):
            basis.append(w)
    x = tuple(map(F, x))
    for b in basis:
        c = dot(x, b) / dot(b, b)
        x = tuple(xi - c*yi for xi, yi in zip(x, b))
    return x


def small_example():
    d, m, eps = 6, 4, F(1, 10**12)
    x = (1,)*d
    n = d-1+m
    z = []
    for l in range(1, n+1):
        a = [l**i for i in range(d-1)]
        z.append(tuple(a + [-sum(a)]))
    columns = [[tuple(v + eps*(l == d-1+j) for v in z[l])
                for l in range(n)] for j in range(m)]
    checked = 0
    for j, rows in enumerate(columns):
        for indices in combinations(range(n), 3):
            r = residual(x, (rows[l] for l in indices))
            assert dot(r, r) > F(d, 2)
            assert all(dot(r, rows[l]) == 0 for l in indices)
            checked += 1
        # Lagrange interpolation through first d-1 nodes cancels common noise.
        t = d+j
        decoder = [F(0)]*n
        decoder[t-1] = 1/eps
        for i in range(1, d):
            decoder[i-1] = -1/eps
            for a in range(1, d):
                if i != a:
                    decoder[i-1] *= F(t-a, i-a)
        for p in range(m):
            assert tuple(dot(decoder, coord) for coord in zip(*columns[p])) == (int(p==j),)*d
        weight = sum(dot(c[t-1], c[t-1]) for c in columns)
        assert weight * decoder[t-1]**2 >= m / eps**2
    return checked


def cuts():
    # For each source, check the deletion bound for all sets, with unit atoms.
    # Density = (sum of reciprocal degrees)^(-1) for identical scalar outputs.
    count = 0
    for neighborhoods in product(range(1, 8), repeat=3):
        degrees = [sum(s >> j & 1 for s in neighborhoods) for j in range(3)]
        costs = [1/sum(F(1, degrees[j]) for j in range(3) if s >> j & 1)
                 for s in neighborhoods]
        for rows, h in product(range(8), repeat=2):
            selected = [p for p, s in enumerate(neighborhoods) if rows >> p & 1 and not s & ~h]
            assert len(selected)**2 <= sum(costs[p] for p in selected)*h.bit_count()
            count += 1
    return count


if __name__ == "__main__":
    print("projection checks", small_example(), "cut checks", cuts())
