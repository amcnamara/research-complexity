"""Small exact probability checks for moment comparison and block duplication."""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import prod


@lru_cache(None)
def subspaces(n, ell):
    if not 0 <= ell <= n:
        return 0
    if ell == 0:
        return 1
    return subspaces(n-1, ell) + 2**(n-ell)*subspaces(n-1, ell-1)


def coefficient(ell, j):
    s = ell - j
    return (-1)**s * 2**(s*(s-1)//2)*subspaces(ell, j)


def inversion():
    count = tails = 0
    for n in range(30):
        for k in range(16):
            for j in range(k+1):
                calc = sum(coefficient(l, j)*subspaces(n, l) for l in range(j, k+1))
                diff = abs(calc - int(n == j))
                if n <= k:
                    assert diff == 0
                assert diff <= 64 * 2**(k*(k-1)//2) * subspaces(n, k)
                count += 1
                tails += int(diff > 0)
    return count, tails


def four_corners():
    # Four pairs picking one of two positions per side. There is
    # no private column for any of the four pairs.
    all_words = Counter()
    below = 0
    for a, b, c, d, t in product(range(8), repeat=5):
        outcomes = []
        for x, y in product((a, b), (c, d)):
            # Direct enumeration of four possible sums in a three-bit toy.
            names = (0, x, y, x ^ y)
            nullity = {1: 0, 2: 1, 4: 2}[names.count(0)]
            marked = names + tuple(z ^ t for z in names)
            nullity_marked = {1: 0, 2: 1, 4: 2, 8: 3}[marked.count(0)]
            for j in range(3):
                assert int(nullity <= j) - int(nullity_marked <= j) == (
                    nullity == j and t in names)
            outcomes.append((nullity, nullity_marked))
        all_words[tuple(outcomes)] += 1
        below += 1
    assert below == 8**5
    # Sum of signed products need not vanish even for different masks.
    p = Q(sum(freq for word, freq in all_words.items() if word[0] == (1, 2)), below)
    corr = sum(freq * prod(int(pair == (1, 2))-p for pair in word)
               for word, freq in all_words.items()) / below
    assert corr > 0
    orders = [(j, r) for j in range(2) for r in range(3+j)]
    count = strict = 0
    for idx in product(orders, repeat=4):
        mean = Q(sum(freq*prod(subspaces(pair[j], r)
                             for pair, (j, r) in zip(word, idx))
                     for word, freq in all_words.items()), below)
        sep = prod(Q(subspaces(2+j, r), 8**r) for j, r in idx)
        assert mean >= sep
        strict += int(mean > sep)
        count += 1
    return below, count, strict, corr


def duplicate():
    # Nonuniform product space. Exhaust all real sign tables on three
    # binary variables and maximize over the three two-variable factors.
    bits = list(product((0, 1), repeat=3))
    wt = [prod((2, 1)[i] for i in x) for x in bits]
    sig = list(product((-1, 1), repeat=4))
    factors = set()
    for a, b, c in product(sig, repeat=3):
        factors.add(tuple(a[2*j+k]*b[2*i+k]*c[2*i+j] for i, j, k in bits))
    for z in product((-1, 1), repeat=8):
        best = max(abs(sum(a*b*c for a, b, c in zip(wt, z, f))) for f in factors)
        box = sum(wt[i]*wt[j]*prod(z[4*x[s]+2*y[t]+w[u]] for s, t, u in bits)
                  for i, r in enumerate(bits) for j, l in enumerate(bits)
                  for x, y, w in [tuple(zip(r, l))])
        assert best**8 <= box*27**6
    return len(factors), len(factors)*2**8


if __name__ == "__main__":
    print("inversions and nonzero tails", inversion())
    print("toy arrays, moments, excesses, centered product", four_corners())
    print("distinct factors and box checks", duplicate())
