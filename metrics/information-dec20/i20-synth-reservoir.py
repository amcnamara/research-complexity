"""Enumerate complete binary libraries, in exact rational arithmetic."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

B = range(2)
keys = list(product(B, repeat=3))  # side, seed, message


def bit(b, p):
    return p if b else 1 - p


def tv(a, b):
    return sum(abs(a[i] - b[i]) for i in set(a) | set(b)) / 2


def check(py, pu, px, pz):
    def joint(x, y, u, z):
        return bit(y, py) * bit(u, pu[y]) * bit(x, px[y][u]) * bit(z, pz[y][u])

    xy, xz = defaultdict(F), defaultdict(F)
    for x, y, u, z in product(B, repeat=4):
        v = joint(x, y, u, z)
        xy[x, y] += v
        xz[x, z] += v
    moments = [F(0)] * 4
    bad = defaultdict(F)
    for x, y, u, z in product(B, repeat=4):
        v = joint(x, y, u, z)
        if not v:
            continue
        r = bit(y, py) * bit(x, px[y][u])
        l1, l2 = r / xy[x, y], r * bit(z, pz[y][u]) / xz[x, z]
        for j, w in enumerate((l1, 1/l1, l2, 1/l2)):
            moments[j] += v * w
        for h in (F(1, 2), F(3, 4), F(1)):
            bad[h, 1] += v * (l1 > 2*h*h)
            bad[h, 2] += v * (l2 > 4*h*h)
    assert all(a <= b for a, b in zip(moments, (2, 1, 4, 2)))
    total = e1 = e2 = error = null = F(0)
    count = 0
    for vector in product(B, repeat=len(keys)):
        lib = dict(zip(keys, vector))
        w = prod(bit(u, pu[y]) for (y, k, m), u in lib.items())
        if not w:
            continue
        count += 1
        total += w
        ideal_xy = [defaultdict(F) for _ in B]
        ideal, actual = defaultdict(F), defaultdict(F)
        for x, y, k in product(B, repeat=3):
            row = [lib[y, k, m] for m in B]
            likelihood = [bit(x, px[y][u]) for u in row]
            norm = sum(likelihood)
            if not norm:
                null += w * xy[x, y] / 2
            for m, u in enumerate(row):
                post = likelihood[m] / norm if norm else F(m == 0)
                ideal_xy[k][x, y] += bit(y, py) * likelihood[m] / 2
                for z in B:
                    d = bit(z, pz[y][u])
                    ideal[x, z] += bit(y, py) * likelihood[m] * d / 4
                    actual[x, z] += xy[x, y] * post * d / 2
        a = sum(tv(j, xy) for j in ideal_xy) / 2
        b, c = tv(ideal, xz), tv(actual, xz)
        assert sum(actual.values()) == sum(ideal.values()) == 1
        assert tv(actual, ideal) <= a and c <= a + b
        e1 += w * a
        e2 += w * b
        error += w * c
    assert total == 1
    for h in (F(1, 2), F(3, 4), F(1)):
        assert e1 <= bad[h, 1] + h / 2
        assert e2 <= bad[h, 2] + h / 2
    print(f"{count} libraries, side mass {py}, mean TV {error}, null mass {null}")
    return null


if __name__ == "__main__":
    coin = F(1, 2)
    split = (F(0), F(1))
    noise = (F(1, 4), F(3, 4))
    assert check(F(1, 2**20), (coin, F(1, 3)), (split, noise), (noise, split)) > 0
    assert check(coin, (coin, coin), (split, split), (noise, noise)) > 0
    assert check(coin, (coin, coin), ((F(0), F(0)), (F(1), F(1))), (split, noise)) == 0
    assert check(F(0), (F(1, 2**20), F(0)), (split, noise), (noise, split)) > 0
