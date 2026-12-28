"""Checks specific to the assigned rank.md revision. Use python3 -B audit.py."""

from itertools import product
from math import comb


def parity(x):
    return x.bit_count() % 2


def evaluate(forms, x):
    return sum(parity(x & row) << j for j, row in enumerate(forms))


def transpose():
    # E lists all 4-bit forms eight times. Evaluate the forms by shared
    # partial sums, including parallel uses, a zero source and cancellations.
    parents = [()] * 4

    def add(*args):
        parents.append(args)
        return len(parents) - 1

    zero = add()
    table = [zero]
    for bit in range(4):
        table += [add(site, bit) for site in table]
    out = [add(site, 0, 0) for site in 8 * table]
    # H has a repeated sample. B has both a repeat and a discarded sample.
    h = [out[2], out[2], out[4]]
    b = [out[1], out[1], zero, out[7]]

    def forward(x):
        vals = [(x >> j) & 1 for j in range(4)]
        for args in parents[4:]:
            vals.append(sum(vals[j] for j in args) % 2)
        return vals

    def reverse(sites, z):
        vals = [0] * len(parents)
        for j, v in enumerate(sites):
            vals[v] ^= (z >> j) & 1
        for v in reversed(range(4, len(parents))):
            for u in parents[v]:
                vals[u] ^= vals[v]
        return sum(vals[j] << j for j in range(4))

    for y in range(16):
        vals = forward(y)
        assert not y or sum(vals[j] for j in out) >= 16
        hy = sum(vals[j] << i for i, j in enumerate(h))
        for z in range(8):
            assert parity(hy & z) == parity(y & reverse(h, z))
    for z in range(8):
        vals = forward(z)  # fourth input padded with zero
        bz = sum(vals[j] << i for i, j in enumerate(b))
        assert bz ^ reverse(h, z) == evaluate([1, 2, 4, 7], z)
    print("transpose pairings and sums", 128, 8)


def tight_sets():
    # Scaled-down integral capacities R=2 on pairs. Check domination,
    # every layer count, and every residual containment bound.
    n, r = 4, 2
    terms = [s for s in range(1 << n) if s.bit_count() == 2]
    test = [s for s in range(1 << n) if s.bit_count() <= 2]
    cap = {s: r**(2 - s.bit_count()) for s in test}

    def contains(item, s):
        return (item & s) == s

    def counts(a):
        return {s: sum(contains(t, s) for t in a) for s in test}

    for mask in range(1 << len(terms)):
        family = [t for j, t in enumerate(terms) if mask >> j & 1]
        a = []
        for t in family:
            if all(u <= cap[s] for s, u in counts(a + [t]).items()):
                a.append(t)
        tight = [s for s, u in counts(a).items() if u == cap[s]]
        assert all(any(contains(t, s) for s in tight) for t in family)
        for j in range(3):
            assert sum(s.bit_count() == j for s in tight) <= comb(2, j) * r**j
        for s in tight:
            residuals = [t ^ s for t in a if contains(t, s)]
            for f in range(1 << n):
                numerator = sum(contains(t, f) for t in residuals)
                assert r**f.bit_count() * numerator <= len(residuals)
    print("families for tight-set counts", 1 << len(terms))


def margins():
    assert 2 * 15**16 < 16**16 and 2 * 31**32 < 32**32
    checks = 0
    for i, offset in product((3, 4, 5, 31, 64, 127, 511, 1024), (-1, 0, 1)):
        w = 2**i + offset
        L = (w-1).bit_length()
        if L < 4:
            continue
        r = 2**17 * w * L
        p = 2**50 * w * r
        h = 256 * r
        R = 2**25 * w
        assert p == 2**17 * R * h
        assert (p-1).bit_length() <= 67 + 3*L
        assert 7*(p//256) - r >= w
        assert r//16 - (404*w+1)*(67+3*L) >= 773*w
        k = 2*w
        trials = 0
        while k:
            trials += (362*w+k-1)//k
            k //= 2
        assert trials <= 726*w and 256 * trials * 64 < R
        assert 236*w + 1 + 2*w - 360*w <= -90*w-1
        assert r >= 2*w and 1-14*w < -1 and -88*w <= -2*w
        checks += 1
    # Sum the layer losses exactly with denominator 2**(34*w).
    for w in range(2, 33):
        scaled = sum(comb(i,j) << (17*(2*w-j))
                     for i in range(w, 2*w+1) for j in range(w, i+1))
        assert scaled <= 1 << (19*w+1)
    print("ceiling and exact loss-sum checks", checks, 31)


if __name__ == "__main__":
    transpose()
    tight_sets()
    margins()
