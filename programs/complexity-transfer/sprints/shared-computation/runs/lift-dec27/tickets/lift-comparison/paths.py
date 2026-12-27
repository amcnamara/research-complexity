"""Checks for the mask-dependent diagonal obstruction, from the ticket directory."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, exp, factorial, log, log2, prod, sqrt


def constants():
    # Analytic lower envelope as a function of the number of bits selected.
    lo = [(4 / 9) * exp(-15.03) * (0.988 * 15) ** j / factorial(j)
          for j in range(1, 16)]
    assert min(lo) > 1e-8 and lo[-1] > 1/40
    assert 15 / (1 - 15/10000) < 15.03
    assert (2/3) * (sqrt(2) + 1) * exp(-7.5) < 0.001
    assert (2/3) * (sqrt(2) + exp(-7.5)) < 1
    assert 0.3 + 800e-9 < 0.31
    assert exp(0.4) * 40 < 99
    assert log2(99) / 4e6 > 1e-7
    assert 3 * (13 + 7.5 * log2(20000)) / 2e6 < 0.001
    assert 2 / 3 * exp(-15.03/2) > 2**-13
    assert 1e-7 - 1e-9 - 2e-8 > 0
    def entropy(p):
        return -p * log2(p) - (1-p) * log2(1-p)
    assert 0.00015 + entropy(1e-6) + 4 * 0.11 < 1
    assert 0.11 + entropy(1e-6) < 0.2
    assert entropy(0.001) + 1e-7 < 0.8
    print("Block envelope at level 15", round(lo[-1], 6),
          "minimum", f"{min(lo):.3g}", "log budget", round(log(99/40) - 0.4, 4))


def block_spectrum():
    # Rational phase with cosine 3/5 and sine 4/5 on small blocks.
    w = 8
    counts = [F(0)] * (1 << w)
    for x in product((-1, 1), repeat=w):
        r, s = F(1), F(0)
        for a in x:
            r, s = (3*r-4*a*s)/5, (4*a*r+3*s)/5
        f = 1 + F(2, 3) * (r + s - F(3, 5)**w)
        assert 0 < f < 2
        for mask in range(1 << w):
            counts[mask] += f * prod(a for i, a in enumerate(x) if mask >> i & 1)
    for mask, moment in enumerate(counts):
        j = mask.bit_count()
        sq = F(4, 9)*F(16, 25)**j*F(9, 25)**(w-j) if j else 1
        assert (moment / 2**w)**2 == sq
    print(len(counts), "exact squared block coefficients")


def order_distribution(blocks, target):
    paths = []
    for drawn in permutations(blocks, target):
        options = [list(permutations(block, 2)) for block in drawn]
        p = F(1, prod(range(len(blocks)-target+1, len(blocks)+1)) *
              prod(map(len, options)))
        for data in product(*options):
            order = tuple(i for pair in data for i in pair)
            paths.append((p, order))
    assert sum(p for p, _ in paths) == 1
    return paths


def small_paths():
    # One completed block and two new blocks. Unequal survivor counts.
    a = [(0, 1), (2, 3, 4)]
    b = [(5, 6), (7, 8, 9), (10, 11)]
    steps = [Counter() for _ in range(6)]
    n = 0
    for (p, aa), (q, bb) in product(order_distribution(a, 1),
                                      order_distribution(b, 2)):
        n += 1
        v = frozenset(aa)
        for j, i in enumerate(bb + tuple(reversed(aa))):
            z = v ^ {i}
            steps[j][v & z, i] += p*q
            v = z
        assert v == frozenset(bb)
    for step in steps:
        assert sum(step.values()) == 1
        for (s, i), p in step.items():
            assert i not in s
            upper = F(1)
            for blocks in (a, b):
                occ = [sum(x in s for x in block) for block in blocks]
                upper /= comb(len(blocks), occ.count(2))
                for block, r in zip(blocks, occ):
                    upper /= comb(len(block), r)
            assert p <= upper
    print(n, "small paths and", sum(map(len, steps)), "distinct step labels")


def restricted():
    # Four words with separated pair differences and one erasure.
    n, h = 6, 1
    support = (0, 3, 12, 48)
    pairs = [a ^ b for a, b in combinations(support, 2)]
    assert min(x.bit_count() for x in pairs) > h
    assert min((a ^ b).bit_count() for a, b in combinations(pairs, 2)) > h
    tests = 0
    for j in range(n):
        live = ((1 << n)-1) ^ (1 << j)
        sets = [s for s in range(1 << n) if not s & ~live]
        projections = {x & live for x in support}
        weights = {s: ((s*19+j*3) % 23) - 10 for s in sets}
        def character(s, z):
            return (-1)**((s & z).bit_count())
        def value(z):
            return sum(weights[s] * character(s, z) for s in sets)
        avg = F(sum(weights.values()), len(sets))
        variation = sum((weights[s] - avg)**2 for s in sets)
        gradient = 0
        for i in range(n):
            bit = 1 << i
            if bit & live:
                ds = {s: weights[s] - weights[s | bit] for s in sets if not s & bit}
                energy = sum(d*d for d in ds.values())
                gradient += energy
                full = rejected = 0
                for z in sets:
                    if z & bit:
                        tests += 1
                        zval = value(z)
                        assert sum(a * character(s, z) for s, a in ds.items()) == zval
                        assert sum((weights[s]-avg)*character(s, z) for s in sets) == zval
                        hits = sum(((x & live) ^ z) in projections for x in support)
                        assert hits <= 2
                        full += zval*zval
                        rejected += zval*zval*(len(support)-hits)
                assert full == len(ds) * energy
                assert rejected >= (len(support)-2) * full
        assert 2*variation <= gradient
    print(tests, "opposite sign tests including rejected restriction")


if __name__ == "__main__":
    constants()
    block_spectrum()
    small_paths()
    restricted()
