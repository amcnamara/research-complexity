"""Finite rational tests for (10) and (11) on overlapping Walsh modes."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def chi(x, s):
    return 1 - 2 * ((x & s).bit_count() % 2)


def inner(u, v):
    return sum(a * b for a, b in zip(u, v)) / F(len(u))


def check():
    n, t = 7, 5
    words = range(1 << n)
    # Each tuple describes a degree-four character. The measured span
    # couples inside modes to outside ones and has no preferred basis.
    a, b, c, e = (15, 23, 99, 120)
    assert all(s.bit_count() == 4 for s in (a, b, c, e))
    u = [chi(x, a) - 2 * chi(x, b) + chi(x, c) for x in words]
    v = [3 * chi(x, a) + chi(x, b) - chi(x, c) + chi(x, e) for x in words]
    assert inner(u, v) == 0
    basis = (u, v)
    modes = [s for s in words if s.bit_count() == 4]

    def project(f):
        coefs = [inner(f, z) / inner(z, z) for z in basis]
        return [sum(c * z[x] for z, c in zip(basis, coefs)) for x in words]

    images = {s: project([chi(x, s) for x in words]) for s in modes}
    assert sum(inner(g, g) for g in images.values()) == len(basis)
    measured = [17 + u[x] + v[x] + 4 * chi(x, 3) - 3 * chi(x, 5) for x in words]
    counts, mass = 0, F(0)
    for chosen in combinations(range(n), t):
        panel = sum(1 << i for i in chosen)
        local = [s for s in modes if s & panel == s]
        envelope = [sum(abs(images[s][x]) for s in local) for x in words]
        kappa = sum(envelope) / len(words)
        mass += kappa
        for seed in words:
            if seed & ~panel or seed >> chosen[0] & 1:
                continue
            d = [(1 << (t - 1)) * int((x & panel) in (seed, seed ^ panel)) for x in words]
            pd = project(d)
            corrected = [(di - qi + wi) / (1 + kappa)
                         for di, qi, wi in zip(d, pd, envelope)]
            assert min(corrected) >= 0 and sum(corrected) == len(words)
            assert all((1 + kappa) * inner(corrected, z) == inner(envelope, z)
                       for z in basis)
            affine = [17 + 4 * chi(x, 3) - 3 * chi(x, 5) for x in words]
            assert (1 + kappa) * inner(corrected, measured) == (
                inner(d, affine) + inner(envelope, measured)
            )
            counts += 1
    mean = mass / comb(n, t)
    assert mean**2 <= F(comb(t, 4)**2 * len(basis), comb(n, 4))
    print("signed sets, conditional laws, mean envelope:", comb(n, t), counts, mean)


if __name__ == "__main__":
    check()
