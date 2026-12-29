"""Exact checks for the translation proof. No mask data or matrix computations."""

from itertools import combinations, product
from math import comb, prod


def rounding(s, a):
    return tuple((a + j) // s for j in range(s))


def project(x):
    return tuple(a - b for a, b in zip(x, rounding(len(x), sum(x))))


def offsets(t):
    """Follow one path between endpoints using only the displacement."""
    u = [0] * len(t)
    yield tuple(u)
    while tuple(u) != t:
        i = next(i for i in range(len(u)) if u[i] < t[i])
        j = next(j for j in range(len(u)) if u[j] > t[j])
        u[i] += 1
        u[j] -= 1
        yield tuple(u)


def cancellations():
    # All masses are unnormalized integers. The signed residual has zero
    # total. This checks cancellation and projection, without using a
    # small upper estimate on the residual or the frequency hypothesis.
    p = {-1: 1, 0: 2, 1: 1}
    h = {-4: 1, 0: -2, 4: 1}
    assert sum(h.values()) == 0
    vals = sorted(p.keys() | h.keys())
    p0 = {z: p.get(z, 0) - h.get(z, 0) for z in vals}
    steps = terms = carries = crossings = controls = 0

    def dist(x):
        a = (0,) * len(x)
        b = (4, -4) + (0,) * (len(x) - 2)
        return min(max(abs(j-k) for j, k in zip(x, y)) for y in (a, b))

    for s in range(2, 5):
        for l in range(-20*s, 20*s + 1):
            assert sum(rounding(s, l)) == l
            assert tuple(x+1 for x in rounding(s, l)) == rounding(s, l+s)
        for size in range(1, s+1):
            for J in combinations(range(s), size):
                outside = [j for j in range(s) if j not in J]
                for values in product(p, repeat=len(outside)):
                    u = [0] * s
                    for i, x in zip(outside, values):
                        u[i] = x
                    y = project(u)
                    assert sum(y) == 0 and max(map(abs, y)) <= 2
                    a = sum(u) % s
                    before = after = 0
                    for shifts in product(h, repeat=len(J)):
                        v = [0] * s
                        for i, x in zip(J, shifts):
                            v[i] = x
                        end = project(tuple(x+z for x, z in zip(u, v)))
                        t = tuple(x - r + l for x, r, l in
                                  zip(v, rounding(s, a+sum(v)), rounding(s, a)))
                        assert end == tuple(x + z for x, z in zip(y, t))
                        carries += int(t != project(v))
                        length = 0
                        reserve = False
                        for idx, off in enumerate(offsets(t)):
                            length = idx
                            assert sum(off) == 0
                            assert all(min(0, z) <= x <= max(0, z) for x, z in zip(off, t))
                            reserve |= dist(tuple(x + z for x, z in zip(y, off))) == 3
                        assert length <= s*(2*max(map(abs, v)) + 1)
                        diff = int(dist(end) <= 2) - int(dist(y) <= 2)
                        if diff:
                            assert reserve
                            crossings += 1
                        mass = prod(h[z] for z in shifts)
                        before += mass * int(dist(end) <= 2)
                        after += mass * diff
                        steps += 1
                    assert before == after
                    terms += 1

        for cutoff in range(1, s + 1):
            for z in product(vals, repeat=s):
                target = prod(p.get(x, 0) for x in z)
                low = high = 0
                for J in range(1 << s):
                    k = J.bit_count()
                    hv = prod(h.get(z[i], 0) for i in range(s) if J & (1 << i))
                    if k < cutoff:
                        low += hv * prod(p0[z[i]] for i in range(s) if not J & (1 << i))
                    else:
                        coeff = sum((-1)**(k-j)*comb(k, j) for j in range(cutoff, k+1))
                        assert abs(coeff) <= 2**k
                        high += coeff * hv * prod(p.get(z[i], 0) for i in range(s)
                                                if not J & (1 << i))
                assert target == low + high
                controls += 1
    assert carries and crossings
    return steps, terms, carries, crossings, controls


def trees():
    from fractions import Fraction as Q

    def total(s):
        if s == 1:
            return Q(0)
        return max(Q(1, child) + total(child) for child in (s//2, (s+1)//2))

    from functools import lru_cache
    total = lru_cache(None)(total)
    for s in range(1, 4097):
        assert total(s) <= 4
    return 4096


if __name__ == "__main__":
    print("projected moves, cancellations, carry controls, crossings, expansions", cancellations())
    print("balanced trees", trees())
