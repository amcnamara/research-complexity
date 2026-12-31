"""Exact finite controls for tree.md. No optimization routines."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def mean(values):
    data = list(values)
    return sum(data, F()) / len(data)


def dist(x, y):
    return (x ^ y).bit_count()


def profiles(v, d):
    top = max(v)
    if not top:
        return [F(0)] * len(v)
    return [min(F(dist(x, y) * top, u) for y, u in enumerate(v) if u)
            for x in range(1 << d)]


def check_cube():
    d = 3
    for v in product(range(3), repeat=1 << d):
        a = profiles(v, d)
        q = mean(F(c, max(1, max(v))) ** 2 for c in v)
        assert q * mean(x*x for x in a) <= 64 * d * (1-q)
    print("cube profiles:", 3 ** (1 << d))


def inspect_tree(v, d, t):
    """Return maximum, mean, ratio, support budget, defect and charge."""
    if t == 0:
        z, = v
        return z, z, F(bool(z)), 0, 0, 0
    size = len(v) >> d
    child = [inspect_tree(v[i:i+size], d, t-1) for i in range(0, len(v), size)]
    vmax = [c[0] for c in child]
    top = max(vmax)
    m = mean(c[1] for c in child)
    r = m / top if top else F(0)
    a = profiles(vmax, d)
    p = mean(x > 0 for x in a)
    f = mean(c[2] ** 2 for c in child) - r**2
    z = r * mean(a)
    assert f >= 0 and z*z <= 64*d*p*f
    ps = p + mean(c[3] for c in child)
    fs = f + mean(c[4] for c in child)
    zs = z + mean(c[5] for c in child)
    assert ps <= 1 and fs <= 1 - r**2 and zs**2 <= 64*d*ps*fs
    return top, m, r, ps, fs, zs


def check_tree():
    for i in range(1 << 8):
        inspect_tree([(i >> j) & 1 for j in range(8)], 1, 3)
    for i in range(1, 129):
        v = [(j * j + 17 * i * j + i) % 19 if i & j else 0 for j in range(64)]
        inspect_tree(v, 2, 3)
    print("descendant maximum and ratio budgets: 384 trees")


def check_caps():
    d = 4
    cube = range(1 << d)
    order = sorted(cube, key=lambda x: (-x.bit_count(), x))
    edges = [(x, y) for i, x in enumerate(order) for y in order[i+1:]]
    assert all(x & ~y for x, y in edges)
    tests = []
    for x, y in edges:
        for z in cube:
            tests.extend([((x,), (y, z)), ((z, x), (z, y))])
    # Two levels, one independent sign vector per level. A high score is
    # exactly d, and avoiding it by two units means at least one bit differs.
    counts = [0] * len(tests)
    for high in product(cube, repeat=2):
        kept = []
        for i, (row, col) in enumerate(tests):
            h = len(row) - 1
            if row[h] == high[h] and all(x != y for x, y in zip(high, col)):
                counts[i] += 1
                kept.append((row, col))
        # Every share 1/d passes the pair-product constraints simultaneously.
        for row, col in kept:
            assert all(any(i != j for i, j in zip(row, other)) for _, other in kept)
            assert dist(row[-1], col[len(row)-1]) <= d
    assert min(counts) == max(counts) == 15
    print("selected pairs:", len(tests), "threshold assignments:", 16**2)


def check_thresholds():
    # An exact binomial window check. Levels chosen in the asymptotic regime.
    for d in (512, 1024, 2048):
        t = d // d.bit_length()
        h = t.bit_length()
        a = 2 * (isqrt(d*h) // 4)
        b = d // 2 + a // 2
        tail = sum(comb(d, j) for j in range(b, d+1))
        assert tail * t >= 2**d
        assert sum(comb(d, j) for j in range(b + a // 8, d+1)) < tail
        assert sum(comb(d, j) for j in range(b-h, d+1)) <= 4*tail
    print("binomial window controls: 3")


if __name__ == "__main__":
    check_cube()
    check_tree()
    check_caps()
    check_thresholds()
