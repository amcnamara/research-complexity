"""Finite checks for the power-sum hand proof. Run with python3.13 -B."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def witnesses(k):
    # kth differences kill degree k-1. Divide by the location then add zero.
    laws = []
    nodes = [(i + 1) ** 4 for i in range(k + 1)]
    coeff = [1 / F(prod(x - y for y in nodes if x != y)) for x in nodes]
    for sign in (-1, 1):
        norm = sum(abs(a) for a in coeff if sign * a > 0)
        w = {i + 1: abs(a) / (norm * nodes[i])
             for i, a in enumerate(coeff) if sign * a > 0}
        w[0] = 1 - sum(w.values())
        assert min(w.values()) >= 0
        assert sum(v * t**4 for t, v in w.items()) == 1
        assert sum(v * t**8 for t, v in w.items()) <= nodes[-1]
        laws.append(w)

    def gap(j):
        return sum((-1)**i * v * t**j
                   for i, law in enumerate(laws) for t, v in law.items())

    assert all(gap(4 * j) == 0 for j in range(k + 1))
    assert all(gap(j) != 0 for j in (1, 2, 3, 5, 6, 7))
    return laws, nodes[-1], gap


def compare(k, n):
    laws, D, gap = witnesses(k)
    step = F(1, 4 * D)
    # Binary reports, P(1) at zero mass and at the active letter.
    # All parameters in [2/5,3/5], alpha=1/2.
    base = [F(9 + (i % 3), 20) for i in range(n)]
    shift = [F(8 + 4 * (i % 2), 20) - base[i] for i in range(n)]
    norms = [b**2 / (a * (1 - a)) for a, b in zip(base, shift)]
    tv, squared, theory = F(0), F(0), F(0)
    for bits in product((0, 1), repeat=n):
        def likelihood(t):
            return prod(a + step * b * t**4 if z else 1 - a - step * b * t**4
                        for a, b, z in zip(base, shift, bits))

        diff = sum((-1)**i * v * likelihood(t)
                   for i, law in enumerate(laws) for t, v in law.items())
        tv += abs(diff) / 2
        squared += diff**2 / likelihood(0)
        j = sum(bits)
        theory += (gap(4 * j) * step**j)**2 * prod(
            a for a, z in zip(norms, bits) if z)
    assert squared == theory
    assert 4 * tv**2 <= squared <= sum(
        comb(n, j) * (step * D)**(2 * j) for j in range(k + 1, n + 1))
    assert (tv == 0) == (n <= k)
    return 2**n


def remainder():
    count = 0
    for a in (1, 2, 3, 5, 6, 7):
        g = F(a, 4)
        coeff = [F(1)]
        for i in range(8):
            coeff.append(coeff[-1] * (g - i) / (i + 1))
        for t in [F(i, 20) for i in range(81)] + [F(100)]:
            z = t**4 - 1
            err = abs(t**a - sum(coeff[j] * z**j for j in range(8)))
            assert err <= 8 * abs(coeff[8]) * z**8 / g
            count += 1
    return count


def folding():
    # Linear maps from three bits to two. Gamma = 3/2.
    # Exact upper bound by Cauchy on the collision mass.
    maps = [[((a & i).bit_count() % 2) + 2 * ((b & i).bit_count() % 2)
             for i in range(8)] for a, b in product(range(8), repeat=2)]
    for i in range(8):
        for j in range(i):
            assert sum(m[i] == m[j] for m in maps) == len(maps) // 4
    cases = 0
    for weights in product(range(3), repeat=8):
        s = sum(weights)
        if s == 0:
            continue
        collision = sum(sum(weights[i] * weights[j] for i in range(8)
                            for j in range(i) if m[i] == m[j]) for m in maps)
        assert 8 * collision == len(maps) * (s*s - sum(i*i for i in weights))
        cases += 1
    return cases


if __name__ == "__main__":
    print("private transcripts", sum(compare(k, n) for k in range(1, 6)
                                     for n in range(k, k + 4)))
    print("Taylor ratios", remainder())
    print("folded input laws with multiplicity", folding())
