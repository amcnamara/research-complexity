"""Finite selector and output projection checks, independent fair input bits."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, log2


def posterior(n):
    words = range(1 << n)
    all_sites = (1 << n) - 1
    fibers = Counter()
    pivots = Counter()
    rows = Counter()
    checked = 0
    for f, x, y, t in product(range(2), words, words, words):
        pivot = y & 1
        message = ((x ^ y ^ (-pivot if f else 0)) & (all_sites - 1)) | (x & 1)
        selected = (x & ~t) | (t & y)
        rows[f, t, selected, message] += 1
        for guessed in (pivot, 1-pivot):
            difference = (message ^ (-guessed if f else 0)) & (all_sites - 1)
            reconstructed = ((selected ^ (t & difference)) & (all_sites - 1)) | (message & 1)
            assert x ^ reconstructed == ((t & ~1) if f and guessed != pivot else 0)
            checked += 1
        if f and not t & 1:
            fibers[t, selected, message] += 1
            pivots[t, selected, message] += pivot
    assert all(k == 2 * pivots[c] for c, k in fibers.items())
    assert all(k == (1 if t & 1 else 2) for (_, t, _, _), k in rows.items())
    return checked, len(fibers)


def output():
    # Seven nonzero columns of the three-dimensional binary vector space.
    # The private word is pairwise independent, with three bits of entropy.
    m = 7
    words = list(product(range(2), repeat=m))
    tape = [tuple((key & col).bit_count() % 2 for col in range(1, m+1)) for key in range(8)]
    weights = Counter()
    for e, bits in product(tape, words):
        count = 1
        for bit, mark in zip(bits, e):
            rate = 1 + 4*mark  # conditional error rate times eight on wrong guess
            count *= rate if bit else 8-rate
        weights[bits] += count
    assert weights.total() == 8**(m+1)
    checks = 0
    for i in range(m):
        for j in range(i):
            for u, v in product(range(2), repeat=2):
                x = sum(w for z, w in weights.items() if z[i] == u and z[j] == v)
                assert F(x, weights.total()) == F((3 if u else 5)*(3 if v else 5), 64)
                checks += 1
    assert weights[(0,)*m] != 8*5**m
    return checks


def gaps():
    h = lambda p: -p*log2(p)-(1-p)*log2(1-p)
    assert h(1/128) < 1/8
    for m in [128, 512, 1024, 4096]:
        assert sum(comb(m, k) for k in range(1, m//128+1)) < 2**(m//8)
    c = (h(3/8) - h(1/8))/2 - 1/8
    assert c > .08
    return c/8


if __name__ == "__main__":
    print("Reconstructions and ambiguous fibers:", posterior(4))
    print("Exact pair cells on wrong branch:", output())
    print("Lower bound on asymptotic excess:", gaps())
