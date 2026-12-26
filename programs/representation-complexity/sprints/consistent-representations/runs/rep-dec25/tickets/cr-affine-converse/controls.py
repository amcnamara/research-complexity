"""Integer checks for the projection counterexamples and the probability bounds."""

from itertools import combinations
from math import comb


def parity(x):
    return x.bit_count() % 2


def project(i, bits):
    return sum(((i >> b) & 1) << j for j, b in enumerate(bits))


def profile(m):
    g = 1 << m
    space = range(g)
    z = 1
    unit = g*(g-1)
    p = [2*(g-2) if not parity(i) else g if i == z else 0 for i in space]
    q = [g if not parity(i) else 2*(g-2) if i == z else g-4 for i in space]
    assert sum(p) == sum(q) == unit
    assert max(p) == max(q) == 2*(g-2)
    for i in space:
        assert q[i] == 2*sum(parity(row & (z ^ i)) == int(row == g-1)
                             for row in range(1, g))
    # Every proper coordinate marginal. Reconstruct the seven-plane mixture.
    marginals = 0
    for r in range(m):
        for bits in combinations(range(m), r):
            u = [0]*(1 << r)
            v = u.copy()
            for i in space:
                j = project(i, bits)
                u[j] += p[i]
                v[j] += q[i]
            assert u == v
            if r == 3:
                for j in range(8):
                    hats = sum(parity((j ^ project(z, bits)) & a) == 0 for a in range(1, 8))
                    assert 8*u[j] == g*(2*hats + g-8)
            marginals += 1
    # Projecting along any one nonzero direction gives a half-balanced law.
    for d in range(1, g):
        assert max(p[i]+p[i ^ d] for i in space)*2 <= unit
    # Exact nearest-plane certificate. The uniform even half has a plane partition.
    assert all(parity(i) == parity(i ^ 3) == parity(i ^ 5) for i in space)
    fixed = 2
    nearest = [(2*(g-3) if not parity(i) else 0) for i in space]
    for y in space:
        if not parity(y):
            plane = z, fixed, y, y ^ z ^ fixed
            assert len(set(plane)) == 4
            for i in plane:
                nearest[i] += 1
    assert sum(nearest) == unit
    assert sum(abs(a-b) for a, b in zip(nearest, p)) == g
    assert p[z] - sum(p[i] for i in space if parity(i) and i != z) == g
    # The m-1 equations written on the same m blocks have different rank.
    for last, count in ((g//4-1, 4), (g-1, 2)):
        rows = [1 << j for j in range(m-2)] + [last]
        assert sum(all(parity(i & a) == 0 for a in rows) for i in space) == count
    if m == 4:
        assert max(p)*60 == 7*unit
        assert 30*g == 2*unit
        assert sorted(u) == [7*unit//60]*7+[11*unit//60]
    return marginals


def tail():
    # At m=64 the collision bound is <1/8. The fourth-power term decreases
    # relative to 2^m by a factor at most (65/64)^4/2 thereafter.
    m = 64
    s = 512*m
    t = s//4
    assert 8*(comb(s, 2)+4*comb(t, 2)+comb(s, 4)) < 1 << m
    assert 8*(24*s*s+s**4) < 24*(1 << m)
    assert 65**4 < 2*64**4
    assert 4*128 > 5*98
    # 4 exp(-m/4) < 1/8, since exp(16) >= 1+16+128.
    assert 32 < 1+16+128


if __name__ == "__main__":
    out = {m: profile(m) for m in range(4, 11)}
    tail()
    print("proper coordinate marginals by m", out, "total", sum(out.values()))
    print("quotient directions", sum((1 << m)-1 for m in out))
    print("paired profiles, distance witnesses, row counts and tail checks passed")
