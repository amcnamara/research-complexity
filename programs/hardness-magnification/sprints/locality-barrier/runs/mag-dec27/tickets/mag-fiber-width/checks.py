"""Small tests of the parity path and shared prefix inequalities."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def span(rows):
    vectors = {0}
    for row in rows:
        vectors |= {row ^ v for v in vectors}
    return vectors


def support(x, b):
    return sum(1 << j for j in range((x.bit_length()+b-1)//b)
               if (x >> (j*b)) % (1 << b))


def closure(rows, m, b, limit):
    remaining = (1 << (b*m))-1
    skipped = 0
    while True:
        small = [support(v & remaining, b) for v in rows if v & remaining]
        small = [s for s in small if s.bit_count() <= limit]
        if not small:
            return skipped
        moved = min(small)
        skipped |= moved
        for j in range(m):
            if (moved >> j) & 1:
                remaining &= ~(((1 << b)-1) << (j*b))


def affine_tests():
    # All input words have four bits. One- and two-row systems, including
    # a dense mask, overlapping comparisons and an adaptive query.
    m, b, Q = 4, 4, 16
    pairs = list(combinations(range(m), 2))
    P = len(pairs)
    samples = [(0x1111, 0x00FF, 0xF00F), (0x0001, 0x0010, 0x1100),
               (0x00FF, 0x00F0, 0x000F), (0x0F0F, 0x3030, 0xFFFF)]
    counts = Counter()
    for z in range(1 << (b*m)):
        words = [(z >> (b*j)) % Q for j in range(m)]
        equal = tuple(e for e, (i, j) in enumerate(pairs) if words[i] == words[j])
        for tree, (root, left, right) in enumerate(samples):
            a = (root & z).bit_count() % 2
            u = ((right if a else left) & z).bit_count() % 2
            counts[tree, a, u, -1] += 1
            for e in equal:
                counts[tree, a, u, e] += 1
            if not equal:
                counts[tree, a, u, 'D'] += 1
            if len(equal) == 1:
                counts[tree, a, u, 'unique', equal[0]] += 1
    leaves = 0
    for tree, (root, left, right) in enumerate(samples):
        marked = [0]*P
        planted = [0]*P
        for a, u in product(range(2), repeat=2):
            rows = span([root, right if a else left])
            S = closure(rows, m, b, 2)
            per_leaf = 0
            for e, (i, j) in enumerate(pairs):
                seen = any((mask << (b*i)) ^ (mask << (b*j)) in rows
                           for mask in range(1, Q))
                if seen:
                    marked[e] += counts[tree, a, u, -1]
                    planted[e] += Q*counts[tree, a, u, e]
                    per_leaf += 1
                else:
                    assert counts[tree, a, u, -1] == Q*counts[tree, a, u, e]
                if not (((S >> i) & 1) and ((S >> j) & 1)):
                    assert not seen
                    assert Q*counts[tree, a, u, 'unique', e] <= 2*counts[tree, a, u, 'D']
            assert per_leaf <= comb(3, 2)
            leaves += 1
        assert marked == planted
        assert sum(marked) <= comb(3, 2)*Q**m
    print(f"{Q**m} lists, {leaves} leaves, all {P} possible planted pairs")


def suffix_tests():
    rng = Random(4047)
    cases = 0
    for d in range(1, 5):
        m, b = 7*d+7, 2
        for _ in range(160):
            # Make M from six independent dense rows when possible.
            prefix = span(rng.getrandbits(m*b) for _ in range(6))
            removed = closure(prefix, m, b, 4*d)
            keep = sum(3 << (b*j) for j in range(m) if not (removed >> j) & 1)
            residual = {x & keep for x in prefix}
            assert removed.bit_count() <= 4*d*6
            assert all(support(x, b).bit_count() > 4*d for x in residual if x)
            # Some extensions are sparse. Others cancel a prefix row.
            extra = []
            for j in range(d):
                i, k = rng.sample(range(m), 2)
                v = (rng.randrange(1, 4) << (b*i)) ^ (rng.randrange(1, 4) << (b*k))
                extra.append((v & keep) ^ rng.choice(sorted(residual)))
            extended = {x ^ v for x in residual for v in span(extra)}
            S = closure(extended, m, b, 2)
            assert S.bit_count() <= 2*d
            assert all(support(x, b) & ~S == 0 for x in extended
                       if support(x, b).bit_count() <= 2)
            cases += 1
    print(f"{cases} residual extensions through depth 4")


def sampling():
    cases = 0
    for W in range(1, 41):
        for q in range(1, 13):
            for t in range(W+1):
                assert t*F(W-t, W)**q <= F(W, q+1)
                for j in range(1, min(t, 4)+1):
                    s = t-j
                    val = comb(t, j)*s*F(W-s, W)**q
                    assert val <= (j+1)**(2*j+1)*F(W, q)**(j+1)
                    cases += 1
    # All weight-j words as candidates, the error word has t ones.
    # Sample q positions with replacement after selecting a candidate.
    W, q = 7, 3
    checked = 0
    for j in (1, 2, 3):
        for t in range(j, W+1):
            ones = set(range(t))
            total = 0
            for candidate in combinations(range(W), j):
                if not set(candidate) <= ones:
                    continue
                mismatches = ones-set(candidate)
                for samples in product(range(W), repeat=q):
                    if mismatches.isdisjoint(samples):
                        total += len(mismatches)
            assert total == comb(t, j)*(t-j)*(W-t+j)**q
            checked += 1
    print(f"{cases} weighted inequalities, {checked} exact overlap counts")


if __name__ == "__main__":
    affine_tests()
    suffix_tests()
    sampling()
