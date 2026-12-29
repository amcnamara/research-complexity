"""Exact rank flags by integer counting, independent of the moment proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def pivot_order(columns):
    pivots = {}
    for v in columns:
        while v:
            new = (v & -v).bit_length()
            if new not in pivots:
                pivots[new] = v
                break
            v ^= pivots[new]
        else:
            return None
    return tuple(pivots)


def placements(order):
    return sum(a < b for i, a in enumerate(order) for b in order[i+1:])


def direct():
    for d in range(1, 5):
        table = Counter(pivot_order(columns)
                        for columns in product(range(1, 2**d), repeat=d))
        table.pop(None, None)
        assert table == {p: 2**(placements(p)+d*(d-1)//2)
                         for p in permutations(range(1, d+1))}
        print("full matrices", d, sum(table.values()), "flags", len(table))


def exact(d, s):
    # Joint success through every leading dimension inside one block.
    # At step j a pivot in row i contributes one factor 2 for each
    # still-unassigned pivot greater than i. Eliminate expired positions.
    states = Counter({(1 << d)-1: 1})
    for j in range(d):
        after = Counter()
        for unused, count in states.items():
            for i in range(max(0, j-s), min(d, j+s+1)):
                if unused & (1 << i):
                    rest = unused ^ (1 << i)
                    if rest % (1 << max(0, j-s+1)) == 0:
                        after[rest] += count << (rest >> (i+1)).bit_count()
        states = after
    return 1-F(states[0], prod(2**k-1 for k in range(1, d+1)))


def bounds(d, s):
    # Keep only distinct witnesses. Include the same shorter interval
    # of internal cuts in both directions as in the asymptotic proof.
    hit = 0
    for k in range(2*s, d-2*s):
        hit += 2**(d-k-1)*(2**(k-s)-1)
        hit += 2**k*(2**(d-k-1-s)-1)
    mu = F(hit, 2**d-1)
    slope = 0
    for k in range(d+1):
        if k > s:
            slope += 2**(k-s-1)*(2**(d-k)-1)
        if k+s < d:
            slope += 2**(d-k-s-1)*(2**k-1)
    return mu-3*mu**2/2, F(slope, 2**d-1)


def test():
    direct()
    for s in range(1, 8):
        for d in range(s+1, 5*s+3):
            lo, hi = bounds(d, s)
            assert lo <= exact(d, s) <= hi
    for d, s in ((36, 6), (72, 7), (144, 8)):
        lo, hi = bounds(d, s)
        failure = exact(d, s)
        assert 0 < lo <= failure <= hi
        print("block", d, "slack", s, "lower, exact, upper",
              *(round(float(p), 7) for p in (lo, failure, hi)))


if __name__ == "__main__":
    test()
