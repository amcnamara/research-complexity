"""Finite checks for the hidden support count. No HC evaluation is used."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product, permutations
from math import comb, prod


def ceiling(d, bits, t):
    u = d-bits
    return 2**bits * sum(comb(u, i) for i in range(t+1))


@lru_cache(None)
def count(blocks, bits, t):
    """Most distinguishable words by a stopping tree, up to 2^bits per leaf."""
    if t < 0:
        return 0
    total = prod(2**n if h is None else comb(n, h) for n, h in blocks)
    best = min(total, 2**bits)
    if best == total:
        return best
    for i, (n, h) in enumerate(blocks):
        if n == 0 or h in (0, n):
            continue
        # Any one slot of this block can be next, by exchangeability.
        left = blocks[:i] + ((n-1, h),) + blocks[i+1:]
        right = blocks[:i] + ((n-1, None if h is None else h-1),) + blocks[i+1:]
        best = max(best, count(left, bits, t-1) + count(right, bits, t))
    return best


def bounds():
    full = balanced = 0
    for d in range(1, 24):
        for bits in range(d+1):
            for t in range(d+1):
                assert count(((d, None),), bits, t) == ceiling(d, bits, t)
                full += 1
    for b in (2, 4, 6, 8):
        for d in range(1, b+1):
            for a in (1, 2, 3):
                options = [(h, comb(b-d, b//2+1-h)) for h in range(d+1)
                           if 0 <= b//2+1-h <= b-d]
                for bits in range(a*d+1):
                    for t in range(a*d+1):
                        hits = sum(prod(c for h, c in group)
                                   * count(tuple((d, h) for h, c in group), bits, t)
                                   for group in product(options, repeat=a))
                        assert hits <= 2**(a*(b-d))*ceiling(a*d, bits, t)
                        assert hits <= comb(b, b//2+1)**a
                        balanced += 1
    print("stopping trees", full, "balanced outside counts", balanced)


def labels():
    # Draw the vector, then ordered designated slots in a single pool.
    # Keep the labelled placement and unassigned degrees, forget the two
    # degrees of each selected edge. All compatible fills must be equiprobable.
    hits = Counter()
    pool = range(4)
    for marked in combinations(range(8), 4):
        for h in (1, 2):
            for pos in combinations(range(3), h):
                choices = [e for e in permutations(pool, 3)
                           if all((i in pos) == (v in marked)
                                  for i, j in enumerate(e) for v in (2*j, 2*j+1))]
                for e in choices:
                    spare = next(iter(set(pool)-set(e)))
                    hits[h, e, 2*spare in marked, pos] += F(1, len(choices))
    for (h, e, x, fill), w in hits.items():
        for pos in combinations(range(3), h):
            assert hits[h, e, x, pos] == w
    assert hits
    print("marked outcomes", len(hits))


if __name__ == "__main__":
    bounds()
    labels()
