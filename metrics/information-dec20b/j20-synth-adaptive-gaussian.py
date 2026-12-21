"""Exact path costs, including zero residuals and a nonglobal shift."""
from fractions import Fraction as F
from itertools import product


def dot(v, w):
    return sum(a*b for a, b in zip(v, w))


def check(path, eta2):
    axes = []
    cost = F(0)
    for v, gap in path:
        for u, z in axes:
            factor = F(dot(v, u), dot(u, u))
            v = tuple(a-factor*b for a, b in zip(v, u))
            gap -= factor*z
        if not dot(v, v):
            if gap:
                return False
            continue
        axes.append((v, gap))
        cost += F(gap**2, dot(v, v))
    h = tuple(sum(F(z*u[i], dot(u, u)) for u, z in axes) for i in range(3))
    assert all(dot(v, h) == z for v, z in path)
    assert dot(h, h) == cost
    return cost <= eta2


def main():
    # The first answer selects one of two groups. Shifts across groups conflict.
    first = ((1, 0, 0), F(1, 5))
    count = 0
    for s in [-1, 1]:
        h = (F(1, 5), F(s, 7), F(1, 9))
        vectors = [(0, 0, 0), (0, 1, 0), (1, 1, 0),
                   (2, 2, 0), (0, 10**20, 1), (0, 10**20+1, 1)]
        for depth in range(5):
            for vs in product(vectors, repeat=depth):
                path = [first]+[(v, dot(v, h)) for v in vs]
                assert check(path, dot(h, h))
                count += 1
    assert not check([first, ((0, 1, 0), F(1, 7)),
                      ((1, 1, 0), F(1, 5)-F(1, 7))], 100)
    assert not check([first, ((0, 1, 0), F(1, 7))], F(1, 25))
    print(count, "feasible paths, inconsistent and over-budget controls passed")


if __name__ == "__main__":
    main()
