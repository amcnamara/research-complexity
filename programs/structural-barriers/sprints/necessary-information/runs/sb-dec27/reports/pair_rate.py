"""Exact checks on a toy two-block experiment and a padded report."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import comb


def posterior_comparison():
    letters = range(3)
    peak = F()
    # Two blocks of three. A miss omits the true letter, and with
    # probability one half also omits an independent other letter.
    for encoder in product(range(2), repeat=9):
        planted, reference = Counter(), Counter()
        counts = defaultdict(lambda: [0, 0, 0])
        for a, b in product(letters, repeat=2):
            u = encoder[3*a+b]
            for j, (x, z) in enumerate(((a, b), (b, a))):
                omitted = [((z,), 2)] + [(tuple(sorted((z, w))), 1)
                                         for w in letters if w != z]
                for y, weight in omitted:
                    key = (j, u, y)
                    counts[key][x] += weight
                    for t in letters:
                        if x != t:
                            planted[key, t, x] += weight
                            reference[key, x, t] += weight

        assert sum(planted.values()) == sum(reference.values()) == 144
        tv = F(sum(abs(planted[k]-reference[k])
                   for k in planted.keys() | reference.keys()), 288)
        swap_tv = F()
        for n in counts.values():
            mass = sum(n)
            p = [F(v, mass) for v in n]
            deviation = sum(abs(a-F(1, 3)) for a in p) / 2
            two = F()
            for x, y in combinations(letters, 2):
                if p[x]+p[y]:
                    two += (p[x]+p[y])/2 * abs(p[x]/(p[x]+p[y])-F(1, 2))
            assert deviation <= F(4, 3) * two
            swap_tv += F(mass, 72) * 2 * two
        assert tv == swap_tv
        peak = max(peak, tv)
    print("512 one-bit encoders, maximum distance", peak)


def sphere():
    # A center is uniform on all seven positions. Only five are tested.
    for positions in combinations(range(7), 5):
        for word in product(range(2), repeat=5):
            errors = []
            for center in product(range(2), repeat=7):
                mismatch = [center[i] ^ x for i, x in zip(positions, word)]
                if sum(mismatch) == 1:
                    errors.append(mismatch)
            assert len(errors) == 2**2 * comb(5, 1)
            assert all(sum(row[j] for row in errors) == 4 for j in range(5))
    print("672 subsets and targets, uniform per-site sphere error")


def budgets():
    # A deterministic bound on the miss probability from (1-p)^M <= exp(-Mp).
    for g in range(24, 257):
        d = g//3-1
        hit = F(comb(g, d), 2**g)
        count = (g*g*hit.denominator + hit.numerator-1)//hit.numerator
        assert count * hit >= g*g
        assert F(d, g) + F(1, g*g) < F(1, 3)
        assert F(7, 16)*(1-F(d, g)) < F(1, 3)
    print("233 integral budgets, errors below one third")


if __name__ == "__main__":
    posterior_comparison()
    sphere()
    budgets()
