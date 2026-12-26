"""Exact checks of affine-plane mixtures and the two TV boundary corrections."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

EPS = F(1, 100)
PLANES = ((0, 1, 2, 3), (0, 1, 6, 7), (0, 3, 5, 6),
          (0, 1, 14, 15), (0, 3, 28, 31), (1, 2, 5, 6))


def profile(a):
    return [a**(5-j) * (1-a)**j for j in map(int.bit_count, range(32))]


def symmetrize(plane):
    a, b, c, d = plane
    assert len(set(plane)) == 4 and a ^ b ^ c ^ d == 0
    counts = Counter()
    for sigma in permutations(range(5)):
        for v in plane:
            counts[sum(1 << sigma[i] for i in range(5) if (v >> i) & 1)] += 1
    assert sum(counts.values()) == 480
    return [F(counts[i], 480) for i in range(32)]


def mix(weights, laws):
    assert len(weights) == len(laws) and min(weights) >= 0 and sum(weights) == 1
    return [sum(w*p for w, p in zip(weights, column)) for column in zip(*laws)]


def tv(p, q):
    assert min(p) >= 0 and min(q) >= 0 and sum(p) == sum(q) == 1
    return sum(abs(x-y) for x, y in zip(p, q)) / 2


def check_planes():
    laws = [symmetrize(plane) for plane in PLANES]
    weights = [F(k, 256) for k in (145, 74, 8, 15, 1, 13)]
    assert mix(weights, laws) == profile(F(3, 4))
    # Test the formulas on the rational part of the interval above the quarter.
    tested = 0
    for i in range(7500, 8001):
        a = F(i, 10000)
        p = profile(a)
        if not F(1, 4) <= p[0] <= F(13, 50):
            continue
        q = [F(1, 4)] + [F(3, 4)*v/(1-p[0]) for v in p[1:]]
        z = [4 * comb(5, j) * q[(1 << j)-1] for j in range(6)]
        weights = [(z[1]-z[3]+z[5])/2, z[3]-z[4]-z[5],
                   1-(z[1]+z[3]+z[5])/2, z[4], z[5]]
        assert mix(weights, laws[:5]) == q
        assert tv(p, q) == p[0] - F(1, 4)
        tested += 1
    return tested


def check_correction():
    tests = 0
    for n in range(1, 201):
        k = max(range(0, n+1, 2), key=lambda j: comb(n, j))
        r = F(2*comb(n, k), 2**n)**5
        eta = EPS * r / 2
        for cap in (F(1, 4), F(1, 2)):
            # Aggregate the special fiber, its complement in cell zero, and all others.
            rho = cap + EPS
            target = [rho*r, rho*(1-r), 1-rho]
            out = [(1-eta)*cap*r + eta, (1-eta)*cap*(1-r), (1-eta)*(1-cap)]
            assert tv(out, target) == EPS - eta*(1-cap)
            assert out[0] <= target[0] and out[1] <= target[1] and out[2] >= target[2]
            tests += 1
    return tests


def check_flat_counts():
    # Enumerate count tuples and verify the three equations per plane.
    tests = 0
    for plane in PLANES:
        a, b, c, _ = plane
        equations = [v for v in range(1, 32)
                     if not ((v & (b ^ a)).bit_count() % 2 or (v & (c ^ a)).bit_count() % 2)]
        assert len(equations) == 7
        rows = next(u for u in combinations(equations, 3) if u[0] ^ u[1] != u[2])
        for counts in product(range(4), repeat=5):
            code = sum((k % 2) << i for i, k in enumerate(counts))
            sums = [sum(k for i, k in enumerate(counts) if v >> i & 1) for v in rows]
            assert (code in plane) == all(s % 2 == (v & a).bit_count() % 2 for s, v in zip(sums, rows))
            tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("rational profiles", check_planes(), "TV corrections", check_correction(),
          "flat memberships", check_flat_counts())
