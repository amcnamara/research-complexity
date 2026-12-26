"""Small exact checks for extraction.md. Standard library, Python 3.10+."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def tilted_moments():
    # With K = 5k+1, perturb by the full parity character. Every product
    # moment through degree 5k stays fixed. Degree 5k+1 must change.
    cases = 0
    for k in range(1, 10):
        n = 5 * k + 1
        a = F(1, 8192)
        mu = 2 * a / (1 + a*a)
        assert n * mu**2 <= F(k, 2**20)
        normal = ((1 - mu**2) * (1 + a*a))**n
        for b in (-1, 1):
            gap, err2, mass = [F(0)]*4, F(0), F(0)
            for ones in range(n + 1):
                zeros = n - ones
                base = F(comb(n, ones), 2**n)
                density = (1 + b * mu)**ones * (1 - b * mu)**zeros
                shift = (-1)**zeros * (1 - mu)**n
                assert density + shift >= 0
                mass += base * (density + shift)
                # Elementary symmetric polynomials of the signs.
                h = [sum((-1)**i * comb(zeros, i) * comb(ones, j-i)
                         for i in range(j+1)) for j in range(k+1)]
                v = sum(h[j] * (-b*a)**j for j in range(k+1))
                p = b * sum((j+1)*x for j, x in enumerate(h))
                err2 += base * (density * v*v / normal - 1)**2
                for j in (1, 2, 3):
                    gap[j-1] += base * shift * v*v * p**j
                gap[3] += base * shift * (-1)**zeros
            assert gap[:3] == [0, 0, 0] and gap[3] > 0 and mass == 1
            assert err2 <= F(1, 2**(14*k))
            cases += 1
    print("perturbed product laws and tilted moments", cases)


def small_law():
    # Separate toy instance. Vary the low five coefficients of a monic
    # degree-five polynomial on the 11 integers modulo 11. A zero is an
    # error column. Check all inputs without using a root bound.
    hist = Counter()
    p = 11
    for coeff in product(range(p), repeat=5):
        errors = 0
        for i in range(p):
            y = 1
            for x in coeff:
                y = (y*i + x) % p
            errors |= int(y == 0) << i
        hist[errors] += 1
    assert max(mask.bit_count() for mask in hist) == 5
    matches = 0
    for select in range(1 << p):
        d = select.bit_count()
        if d > 5:
            continue
        counts = Counter()
        for mask, weight in hist.items():
            counts[mask & select] += weight
        assert len(counts) == 2**d
        for outcome, w in counts.items():
            assert w == (p-1)**(d-outcome.bit_count()) * p**(5-d)
        matches += 1
    print("toy seeds", sum(hist.values()), "joint laws", matches,
          "minimum correct", p - max(m.bit_count() for m in hist), "of", p)


def taps(blocks, probe):
    # Each block is (guard, frozen one, frozen zero).
    g, a, c = zip(*blocks)
    lo = [x | y for x, y in zip(g, a)]
    hi = [x & y for x, y in zip(g, c)]
    out = []
    def append_cut(e, z1, z0):
        out.extend((e, z1, z0, e | z1, e & z0))
    for j in (1, 2, 3):
        v = 3 if all(g) else 2*(probe & g[0]) + g[1] + g[2]
        w = 1 + 2*(probe & lo[0]) + lo[1] + lo[2]
        append_cut(v >= j, any(hi) or w >= j, any(hi) or w >= j+3)
    # The four extra draws ignore the first block.
    v, w = sum(g[1:]), sum(lo[1:]) + sum(hi[1:])
    cuts = []
    for j in range(3):
        cuts.extend((v >= j, v >= j and w >= j+1))
    for pos, bit in product((1, 3), (0, 1)):
        label = [0, bit, bit, bit, bit, 1]
        label[pos:pos+2] = [1, 0]
        l, j, t = (s for s in range(1, 6) if label[s] != label[s-1])
        append_cut(cuts[j], cuts[t] or cuts[l], cuts[t])
    return out


def restrictions():
    # Others may be ANY compatible frozen values and guards. If block
    # zero is fixed its probe is constant. Otherwise the probe varies.
    options = [(g, a, c) for g, a, c in product(range(2), repeat=3) if c <= a]
    cases = 0
    for i, x, y in product(range(3), options, options):
        for fixed in ((None,) if i == 0 else (0, 1)):
            table = {}
            for anti, probe in product((0, 1), repeat=2):
                blocks = [x, y]
                blocks.insert(i, (anti, 1, 0))
                table[anti, probe] = taps(blocks, probe if fixed is None else fixed)
            for l, r, u, v in zip(table[0, 0], table[0, 1], table[1, 0], table[1, 1]):
                assert l <= r <= v and l <= u <= v
                cases += 1
    print("restricted tap tables", cases)


if __name__ == "__main__":
    tilted_moments()
    small_law()
    restrictions()
