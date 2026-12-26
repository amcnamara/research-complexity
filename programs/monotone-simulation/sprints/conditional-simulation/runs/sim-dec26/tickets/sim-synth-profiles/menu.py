"""Exact marked laws for one group, two disjoint pools and two extra slots."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

pools = (range(3), range(3, 6))
blocks = (range(2), range(2, 4))


def ends(i):
    return (2*i, 2*i+1)


def choices(d, A, j):
    return [p for p in permutations(pools[j], 2)
            if all((s in A) == (v in d)
                   for s, i in zip(blocks[j], p) for v in ends(i))]


def law(t):
    # The four remaining labels go on the two extra slots by degree, sorted.
    # Their degrees never change in a reversal.
    q = F(1, comb(12, 2*t) * comb(6, t))
    for c in combinations(range(12), 2*t):
        d = frozenset(c)
        for fill in combinations(range(6), t):
            A = frozenset(fill)
            B, C = (choices(d, A, j) for j in range(2))
            if B and C:
                for b, z in product(B, C):
                    yield (d, A, b+z), q / (len(B)*len(C))


def test_reverse():
    forward = [defaultdict(F), defaultdict(F)]
    zero_trials = 0
    for (d, A, edges), p in law(3):
        for j in range(2):
            low = [s for s in blocks[j] if s not in A]
            for s in low:
                key = d.union(ends(edges[s])), A.union([s]), edges
                forward[j][key] += p / len(low)
            # All masks on one block when the old bit is zero.
            for m in range(4):
                T = {s for s in blocks[j] if m >> (s % 2) & 1}
                if low:
                    hit = sum(F(s in T, len(low)) for s in low)
                    assert hit == F(len(T.intersection(low)), len(low))
                    zero_trials += 1
    counts, both = 0, 0
    hist = F(comb(12, 8), comb(12, 6))
    for (d, A, edges), q in law(4):
        reached = 0
        for j in range(2):
            h = len(A.intersection(blocks[j]))
            l = len(blocks[j]) - h
            n = sum(all(v in d for v in ends(i)) for i in pools[j])
            m = sum(all(v not in d for v in ends(i)) for i in pools[j])
            predicted = hist * F(comb(6, 4), comb(6, 3)) * F(n, m+1) * F(h, l+1)
            actual = forward[j].pop((d, A, edges), F(0)) / q
            assert actual == predicted
            reached += actual > 0
            counts += 1
        both += reached == 2
    assert not any(forward) and both
    print("inverse ratios", counts, "both choices", both, "zero masks", zero_trials)


def test_cover():
    cases = 0
    for L in range(1, 10):
        for k in range(1, L+1):
            for h in range(1, k+1):
                B = list(map(set, combinations(range(L), k)))
                for A in combinations(range(L), h):
                    n = sum(S.issuperset(A) for S in B)
                    assert F(n, len(B)) == F(comb(k, h), comb(L, h))
                    cases += 1
    print("menu inclusion", cases)


if __name__ == "__main__":
    test_reverse()
    test_cover()
