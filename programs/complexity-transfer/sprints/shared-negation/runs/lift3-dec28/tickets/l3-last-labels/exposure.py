"""Exact tests for the two adverse laws and the overlapping masks."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random


def test_masks():
    n = 4
    sets = [(mask, w) for mask in range(1, 1 << n)
            for w in range(mask.bit_count()+1)]
    checks = 0
    for masks in combinations(sets, 3):
        for x in range(1 << n):
            count = [(x & s).bit_count() for s, _ in masks]
            flags = [c > w for c, (_, w) in zip(count, masks)]
            d = sum(flags)
            for i in range(n):
                bit = 1 << i
                supplied = any(s & bit and sum(flags[:j]+flags[j+1:]) >= d
                               and (s & x & ~bit).bit_count() >= w
                               for j, (s, w) in enumerate(masks))
                assert supplied == (not x & bit and
                                    any(s & bit and count[j] == w
                                        for j, (s, w) in enumerate(masks)))
                if supplied:
                    assert sum(((x | bit) & s).bit_count() > w
                               for s, w in masks) > d
                checks += 1
    return checks


def test_motion():
    # Increasing codes on an actual Boolean cube. Certification is tested
    # only on positive hits in the same rank.
    rng = Random(74)
    n = 5
    for _ in range(150):
        thresholds = [rng.randrange(1 << n) for _ in range(12)]
        codes = [sum(x & t == t for t in thresholds) for x in range(1 << n)]
        mass = [F(0) for _ in codes]
        for x, code in enumerate(codes):
            if not code % 2 or x == (1 << n)-1:
                continue
            count = 0
            for i in range(n):
                bit = 1 << i
                if x & bit:
                    continue
                # Minimal term at x, assumed sound only on hits of its rank.
                if all(not (z & bit and z & x == x and value == code)
                       for z, value in enumerate(codes)):
                    assert codes[x | bit]//2 > code//2
                    count += 1
            mass[x] = F(count, n-x.bit_count())
        total = 0
        for order in permutations(range(n)):
            x = 0
            for i in order:
                total += mass[x]
                x |= 1 << i
        assert total <= 120*(codes[-1]//2 - codes[0]//2)
    return 150*120


def test_sweep():
    # A_trial(X_i) <= A_trial(Y_i). Interleaved post-step and failure
    # codes also enforce Y_(i+1) below X_i. Check both terms of (15).
    counts = 0
    heights = range(7)
    for a, b, c, d, e, f in product(heights, repeat=6):
        if not (c <= b and e <= d):
            continue
        pos, neg = (b, d, f), (a, c, e)
        upper = sum((x+1)//2-(y+1)//2 for x, y in zip(pos, neg))
        diff = sum(x % 2 - y % 2 for x, y in zip(pos, neg))
        assert diff + f//2 - a//2 <= upper
        if upper <= 0:
            for M in range(1, 4):
                assert F(diff, 3) + F(M, 3)*F(f//2-a//2, M) <= 0
            counts += 1
    return counts


def test_changed():
    # Two large factors with the left cable duplicated, arbitrary small bits.
    n = 0
    for r, l, q, s, t, pad in product(range(2), range(2), range(2),
                                      range(2), range(2), range(4)):
        weight = r+l+q+pad
        chosen = (1, 3, 5)
        b = sum(weight > w for w in chosen)
        exact = any(weight >= w and b-(weight > w) >= b for w in chosen)
        inputs = [r, l, q]
        rails = [any(weight-u >= w and b-(weight > w) >= b for w in chosen)
                 for u in inputs]
        if exact:
            assert rails == [not u for u in inputs]
        assert exact == (weight in chosen)
        # No negative literals required on s,t.
        small_rank = (s+t)//2
        shifted = [s+t+2*z >= (small_rank+1)*2 for z in (s, t)]
        assert shifted == [s, t]
        assert (exact and (r or (l and q and all(shifted)))) == (
            weight in chosen and (r or (l and q and s and t)))
        n += 1
    return n


if __name__ == "__main__":
    print(test_sweep(), "adverse three-step comparisons")
    print(test_motion(), "permutation paths")
    print(test_masks(), "raw mask literals")
    print(test_changed(), "changed-comparison controls")
