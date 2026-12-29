"""Exact incidence counts in the small controls for the hidden-block proof."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def mixtures():
    checks = Counter()
    for n, base, k, r in ((7, 2, 1, 2), (8, 1, 2, 2), (8, 2, 1, 3)):
        u = frozenset(range(n))
        xy, yf, xc, yc = Counter(), Counter(), Counter(), Counter()
        for s in map(frozenset, combinations(u, base)):
            for a in map(frozenset, combinations(u-s, k)):
                fresh = list(map(frozenset, combinations(u-s-a, r)))
                for i, j in product(fresh, repeat=2):
                    x, y = s | i, s | a | j
                    assert len(y-x) >= k and len(x-a) == len(y-a)
                    xc[s, i] += 1
                    yc[y] += 1
                    for size in (1, 2):
                        for h in combinations(u-x, size):
                            xy[s, i, h] += set(h) <= y-x
                        for h in combinations(y, size):
                            yf[y, h] += set(h) <= y-s
                    checks['couplings'] += 1
        for (s, i, h), number in xy.items():
            den = n-base-r
            assert Fraction(number, xc[s, i]) <= Fraction(k+r, min(den, n-base-k))**len(h)
            checks['success_hits'] += 1
        for (y, h), number in yf.items():
            ratio = Fraction(comb(r+k, len(h)), comb(len(y), len(h)))
            assert Fraction(number, yc[y]) == ratio
            checks['failure_hits'] += 1
    return checks


def local_counts():
    checks = Counter()
    # Prescribed sum and independent extensions in spaces of 3 or 4 bits.
    # Count completions for every exposed proper prefix, including impossible ones.
    for dim, k, r in ((3, 0, 2), (4, 1, 2), (4, 0, 3)):
        for sign in (0, 1):
            fixed_bits = 1 if sign else 1+k
            size = 1 << dim
            def independent(xs):
                seen = set(range(1 << fixed_bits))
                for x in xs:
                    if x in seen:
                        return False
                    seen |= {y ^ x for y in seen}
                return True

            def good(xs):
                if sign:
                    return independent(xs[:-1]) and (
                        xs[0] ^ xs[1] ^ (xs[2] if r == 3 else 0)) == 1
                return independent(xs)

            outcomes = list(product(range(size), repeat=r))
            want = prod(size-(1 << (fixed_bits+i)) for i in range(r-sign))
            assert sum(map(good, outcomes)) == want
            for h in range(r):
                counts = Counter(xs[:h] for xs in outcomes if good(xs))
                possible = prod(size-(1 << (fixed_bits+i)) for i in range(h))
                assert len(counts) == possible
                for a in product(range(size), repeat=h):
                    assert counts[a] == (want//possible if independent(a) else 0)
                    checks['overlaps'] += 1
    return checks


def clipping():
    checks = Counter()
    # One-sided loads sometimes need all k hits. Include arbitrary tie width.
    for n in range(2, 8):
        for x, y, e in product(range(1 << n), repeat=3):
            k = y.bit_count() - x.bit_count()
            if k <= 0:
                continue
            loss = (y & ~x & e).bit_count()
            difference = (y & ~e).bit_count() - (x & ~e).bit_count()
            assert loss >= k-difference
            if difference < k:
                checks['compressed_gaps'] += 1
    return checks


if __name__ == '__main__':
    print(dict(mixtures() + local_counts() + clipping()))
