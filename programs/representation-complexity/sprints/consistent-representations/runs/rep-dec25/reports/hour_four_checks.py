"""Exact profile and count checks for changing a visible marginal in hour four."""

from fractions import Fraction as F
from math import comb
from itertools import product

a = F(1, 250)
half = F(1, 2)
epsilon = F(1, 100)
plane = (0, 3, 5, 6)
target = {
    (y, c): half * (F(1, 4) + (1 - 2 * y) * (3 if c == 0 else -1) * a)
    for y in (0, 1)
    for c in plane
}


def baseline(u):
    return {(y, c): (half + (2 * y - 1) * u) / 4 for y, c in target}


def tv(p, q):
    return sum(abs(p[x] - q[x]) for x in p) / 2


def threshold(u):
    return max(0, 3 * a / 2 + u / 4) + max(0, 3 * a / 2 - 3 * u / 4)


def repair(n):
    # Enumerate count triples, each weighted by its actual multiplicity.
    cells = {c: [] for c in plane}
    for counts in product(range(n + 1), repeat=3):
        c = sum((k % 2) << j for j, k in enumerate(counts))
        if c in cells:
            i, j, k = counts
            cells[c].append(comb(n, i) * comb(n, j) * comb(n, k))
    size = 2 ** (3 * n - 3)
    assert all(sum(row) == size for row in cells.values())
    chosen = cells[0].index(max(cells[0]))
    delta = F(1, 1000 * (n + 1) ** 3)
    err = 0
    total = [0, 0]
    for (y, c), mass in baseline(a).items():
        for j, multiplicity in enumerate(cells[c]):
            share = F(multiplicity, size)
            q = (mass - (1 - y) * delta / 4) * share
            if (y, c, j) == (0, 0, chosen):
                q += delta
            total[y] += q
            err += abs(q - share * target[y, c])
    assert total == [half - a, half + a]
    assert err / 2 == epsilon - 3 * delta / 4


if __name__ == "__main__":
    assert sum(target.values()) == 1
    assert all(target[0, c] + target[1, c] == F(1, 4) for c in plane)
    assert tv(target, baseline(0)) == 3 * a > epsilon
    assert tv(target, baseline(2 * a)) == 2 * a < epsilon
    for k in range(-500, 501):
        u = F(k, 1000)
        best = 3 * a - min(abs(u), 2 * a) / 2
        assert tv(target, baseline(u)) >= threshold(u) >= best
        assert tv(target, baseline(min(abs(u), 2 * a))) == best
    for n in range(1, 17):
        repair(n)
    print("1001 marginal shifts and 16 boundary repairs passed")
