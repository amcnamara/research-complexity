"""Integer replay of mixed layouts with one common box, Q_old a point.
Use M = B so M g_ik is integral. No search for lifts or enumeration of words.
"""

from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations, product

from controls import kernel, energy

N, D, P, R, T = 18, 6, 6, 3, 2
B = 1 << (R - 1)
BASE = 4096
PAIRS = tuple(permutations(range(N), 2))
Layout = tuple(range(N))


def raw(layout, h, mask, payload):
    """Scores on each segment displacement, from multilinear coefficients."""
    coeff = {i: 1 for i in mask}
    coeff.update({layout[D + P + R * h + k]: -(1 << k) for k in range(R)})

    def score(i, k):
        u, v = coeff.get(i, 0), coeff.get(k, 0)
        if payload is None:
            return 2 * B * u * v + v * v
        return B * (u * v - (i == payload) * v - (k == payload) * u) + v * (v + 1) // 2

    return tuple(score(i, k) for i, k in PAIRS)


def corner(price):
    return tuple(int(z <= 0) for z in price)  # same tie rule on every leaf


def gap(price, column):
    return sum(v * z - min(0, v) for v, z in zip(price, column))


def prices(layout, path):
    p = (0,) * len(PAIRS)
    for h, mask in enumerate(path):
        c = 0
        for y in (*layout[D:D + P], None):
            f = raw(layout, h, mask, y)
            assert max(map(abs, f)) < BASE
            new = tuple(a * BASE + b for a, b in zip(p, f))
            assert all(a == 0 or a * b > 0 for a, b in zip(p, new))
            p = new
            c = c * BASE + 1
            yield p, c


def anchor(layout, h):
    return layout[D + P + R * (h + 1) - 1]


def local():
    masks = [frozenset(j for j in range(D) if i >> j & 1) for i in range(1 << D)]
    readings = {a: [raw(Layout, 0, a, y) for y in range(D, D + P)] for a in masks}
    count = 0
    for a, b in permutations(masks, 2):
        for row in readings[a]:
            z = corner(readings[b][0])
            for idx, (i, k) in enumerate(PAIRS):
                if k == anchor(Layout, 0):
                    assert z[idx] == int(i in b)
                    if i < D:
                        assert row[idx] == (B - 1) * B // 2 - B * B * int(i in a)
                    else:
                        assert row[idx] >= (B - 1) * B // 2
            diff = sum(abs(x - y) for x, y in zip(row, readings[b][0]))
            assert B * B * len(a ^ b) <= 4 * gap(row, z) <= 4 * diff
            assert diff <= 128 * B * B * len(a ^ b)
            count += 1
    print(count, "sibling differences with all payload positions")


@dataclass
class Probe:
    k: int
    a: frozenset
    b: frozenset
    w: tuple
    z: tuple
    c: int


def probe(layout, path, h, j):
    # End keeps the prefix, drops one data bit and can change the suffix.
    a = path[h]
    b = a - {min(a)}
    end = path[:h] + (b,) + tuple(frozenset(layout[:D]) - s for s in path[h + 1:])
    start_prices = list(prices(layout, path))
    end_prices = list(prices(layout, end))
    w, c = start_prices[h * (P + 1) + j]
    other = end_prices[h * (P + 1) + j][0]
    z = corner(end_prices[-1][0])
    z0 = corner(start_prices[-1][0])
    assert not gap(other, z) and not gap(w, z0)
    assert min(gap(w, z), gap(other, z0)) >= 1
    return Probe(anchor(layout, h), a, b, w, z, c)


def pool():
    probes = []
    triangular = []
    for seed, rev in product(range(4), (False, True)):
        layout = Layout[seed:] + Layout[:seed]
        if rev:
            layout = layout[D:D + P] + layout[:D] + layout[-R:] + layout[-2 * R:-R]
        path = (frozenset(layout[:3]), frozenset(layout[1:5]))
        for j in (0, P - 1):
            i = len(probes)
            probes.extend(probe(layout, path, h, j) for h in range(T))
            triangular.append((i, i + 1))
        probes.append(probe(layout, (path[1], path[0]), 1, 2))
    a = [[gap(e.w, f.z) for f in probes] for e in probes]
    k = kernel(a)
    for i, e in enumerate(probes):
        assert a[i][i] <= 128 * B * B * e.c * len(e.a ^ e.b)
        for j, f in enumerate(probes):
            if e.k == f.k:
                assert 4 * a[i][j] >= B * B * e.c * len(e.a ^ f.b)
    for i, j in triangular:
        assert a[i][j] == k[i][j] == 0 and a[j][i] > 0
    x = [Fraction(1, len(probes))] * len(probes)
    assert 6 * 24 * 512**2 * len({e.k for e in probes}) * energy(k, x) >= 1
    print(len(probes)**2, "whole-table entries,", len(triangular), "triangular pairs")


def atoms():
    # Integrate the threshold exactly on squared-size dimensions.
    d = 4
    points = tuple(product((0, 1), repeat=d))
    cutoff = 8 * 2
    for a, b in product(points, repeat=2):
        mass = 0
        h = sum(i != j for i, j in zip(a, b))
        for coins in product((-1, 1), repeat=d):
            u, v = (sum(x * y for x, y in zip(s, coins)) for s in (a, b))
            assert abs(u - v) <= h and max(abs(u), abs(v)) <= cutoff
            mass += max(0, u - v)**2
        assert Fraction(mass, 4 * cutoff * 2**d) == Fraction(h, 64 * 2)
    print(len(points)**2, "threshold expectations")


if __name__ == "__main__":
    local()
    pool()
    atoms()
