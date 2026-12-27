"""Finite checks on exposure of one draw, with arbitrary common rules."""
from itertools import product
from math import log2


def binary_demo():
    # Each row is the conditional chance of picking one of two rules
    # given a uniform atom. Each fixed rule catches at most two atoms.
    atoms = 4
    caps = [i for i in range(1, 1 << atoms) if i.bit_count() <= 2]
    checked = worst = strict = 0
    for a, b in product(caps, repeat=2):
        for code in product(range(3), repeat=atoms):
            joint = [[v, 2-v] for v in code]
            total = 2 * atoms
            p = sum(joint[x][r] for r, hits in enumerate([a, b])
                    for x in range(atoms) if hits >> x & 1)
            assert p <= 2 * (a | b).bit_count()
            prob = p / total
            d = log2(atoms / max(a.bit_count(), b.bit_count()))
            information = 0
            for r in (0, 1):
                mass = sum(row[r] for row in joint)
                for row in joint:
                    if row[r]:
                        information += row[r] / total * log2(atoms * row[r] / mass)
            # H(X | rule) <= H(hit | rule) + expected log list size.
            entropy = -sum(v*log2(v) for v in (prob, 1-prob) if v)
            assert prob * d <= information + entropy + 1e-12
            strict += (a & b == 0 and prob == 1 and d == 1)
            worst += prob > 2**(-d)
            checked += 1
    assert strict > 0 and worst > 0
    print("channels tested, adaptive gains, perfect disjoint hits", checked, worst, strict)


def margins():
    # M is the support size, H the observation scale. Use exact powers.
    for z in range(512, 512*1001, 512):
        for m in [32*z, 33*z]:
            assert 3*m*512 < (1 << 16)*z
            assert 8*z + 1 <= m - z//512
            assert m-z//32 + z//128 - (m-z//512-1) == 1 - 11*z//512
    print("integer margin cases", 2000)


if __name__ == "__main__":
    binary_demo()
    margins()
