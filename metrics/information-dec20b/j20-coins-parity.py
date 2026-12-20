"""Finite controls for the positive parity perturbation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log2


def projection():
    # Binary pair inputs and ternary noisy erasures with crossover 1/8.
    n = 3
    bits = range(1 << n)
    observations = list(product(range(3), repeat=n))
    checks = rows = 0
    for x, d in product(bits, repeat=2):
        mixed = Counter()
        base = Counter()
        for obs in observations:
            mask = sum(1 << j for j, c in enumerate(obs) if c != 2)
            index = (mask * mask + mask // 2) % 5
            required = ((d * (index+1)) ^ (index*3)).bit_count() % 2
            weight = 1
            for j, c in enumerate(obs):
                weight *= 8 if c == 2 else (7 if (x >> j & 1) == c else 1)
            for extra in bits:
                z = tuple((c, extra >> j & 1) for j, c in enumerate(obs))
                base[z] = 2*weight
                mixed[z] = weight * (3 if extra.bit_count() % 2 == required else 1)
                assert F(mixed[z], base[z]) in (F(1, 2), F(3, 2))
        assert mixed.total() == base.total()
        assert 4*(mixed-base).total() == base.total()
        for keep in range((1 << n)-1):
            def marginal(row):
                out = Counter()
                for z, count in row.items():
                    out[tuple(v for j, v in enumerate(z) if keep >> j & 1)] += count
                return out
            assert marginal(mixed) == marginal(base)
            checks += 1
        rows += 1
    return rows, checks


def adaptive():
    # One stochastic message and three candidate indices depending on X and M.
    # Charge each extra index separately, without conditioning on the others.
    n = 5
    words = range(1 << n)
    fibers = 0
    ranks = [0, 0, 0]
    for w, r in product(words, range(3)):
        joint = Counter()
        for x, m in product(words, range(2)):
            value = (x*x+x+3) % 11
            label = (x*(r+1) + m + (x >> r)) % 4
            joint[x, m, label] = (value if m else 11-value)*7**(n-(w ^ x).bit_count())
        for m, label in product(range(2), range(4)):
            mass = sum(joint[x, m, label] for x in words)
            if not mass:
                continue
            bound = log2(joint.total()/mass)
            summed = 0
            for i in range(n):
                mismatch = sum(joint[x, m, label] for x in words if (w ^ x) >> i & 1)
                p = mismatch / mass
                summed += sum(a*log2(a/b) for a, b in [(p, 1/8), (1-p, 7/8)] if a)
            assert summed <= bound + 1e-12
            ranks[r] += 1
            fibers += 1
    assert min(ranks)
    return fibers


def exponents():
    q = F(1, 1 << 2048)
    tau = q/512
    h = 1024/q
    assert h.denominator == 1 and (q/128-tau)*h == 6
    assert (F(1, 4)-2*tau)*h > 6
    assert (F(31, 8)-tau)*h > 6
    return 3


if __name__ == "__main__":
    print("Positive rows and proper projections:", projection())
    print("Posterior fibers:", adaptive())
    print("Rational exponent checks:", exponents())
