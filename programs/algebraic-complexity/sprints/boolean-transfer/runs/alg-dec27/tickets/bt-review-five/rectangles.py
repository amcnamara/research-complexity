"""Exact structural tests for the single list on the binary cube."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb


def joint_checks():
    # Two zero positions on each side. Their partners form a uniform
    # two-subset. Each nonzero pairing cancels with probability 1/3.
    # Here q=4 is a toy alphabet for checking the joint bounds.
    hits = Counter()
    for right_zeros in combinations(range(8), 2):
        mask = sum(1 << i for i in right_zeros)
        both = mask & 3
        eligible = [i for i in range(2, 8) if i not in right_zeros]
        for r in range(1 << len(eligible)):
            chosen = sum(1 << x for j, x in enumerate(eligible) if r >> j & 1)
            hits[both | chosen] += F(2**(len(eligible)-r.bit_count()),
                                     comb(8, 2) * 3**len(eligible))
    assert sum(hits.values()) == 1
    for subset in range(256):
        prob = sum(p for mask, p in hits.items() if mask & subset == subset)
        bound = F(1, 4)**(subset & 3).bit_count() * F(1, 3)**(subset >> 2).bit_count()
        assert prob <= bound
        if subset == 3:
            assert prob == F(1, 28) < bound  # dependence
    mgf = sum(p * 2**mask.bit_count() for mask, p in hits.items())
    assert mgf <= F(5, 4)**2 * F(4, 3)**6

    # At the proof constants average over the exact zero overlap X.
    # M-a-c+X nonzero pairings remain given child zero counts a,c.
    for b in (2, 4):
        m = 64*b
        for a, c in product(range(0, m//16+1, 2), repeat=2):
            moment = sum(F(comb(a, i)*comb(m-a, c-i), comb(m, c))
                         * 2**i * F(512, 511)**(m-a-c+i)
                         for i in range(min(a, c)+1))
            assert moment <= F(17, 16)**a * F(512, 511)**(m-a) <= 4**b
    print("256 joint bounds and exact overlap moments passed")


def cube(nbits, alpha):
    # Deterministic valid trees up through four bits. At each two-bit
    # node keep both bits. At the four-bit parent deliberately align a
    # fraction of the two planes, so some non-neighbors really collide.
    beta = min(alpha, F(1, 16))
    s = ceil(4/beta)
    q = 1 << (ceil(1+16/beta)-1).bit_length()
    n = 1 << (nbits-1).bit_length()
    m, depth = s*n, n.bit_length()-1
    den = m*q
    words = range(1 << nbits)
    terms = Counter()
    budget = count = 0

    def rectangle(left, right, multiplicity, weight):
        nonlocal count
        if left and right and multiplicity:
            terms[left, right] += multiplicity*weight
            count += multiplicity
            assert not left & right

    def merge(left, right, span, multiplicity):
        nonlocal budget
        # Count all copies before combining equal rectangles. Evaluate
        # their two sides on actual words, with zero padding implicit.
        for chi in range(1, q):
            tests = [0]*4
            for w in words:
                a = (chi & left(w)).bit_count() % 2
                b = (chi & right(w)).bit_count() % 2
                tests[2*a+b] |= 1 << w
            for t in range(4):
                rectangle(tests[t], tests[3-t], multiplicity, 4*(n//span))
            budget += 4*multiplicity

    if n >= 2:
        for bit in range(0, n, 2):
            merge(lambda w: (w >> bit) & 1, lambda w: 2*((w >> (bit+1)) & 1), 2, 2*s)
    if n == 4:
        overlap = int(beta*m)
        merge(lambda w: w & 3, lambda w: w >> 2, 4, overlap)
        merge(lambda w: w & 3, lambda w: w & 12, 4, m-overlap)
    assert count <= budget == 4*(q-1)*m*depth
    unit_count = count
    assert (unit_count == 0) == (nbits == 1)
    unit = terms
    terms = Counter()
    for i in range(nbits):
        sets = [sum(1 << w for w in words if (w >> i) & 1 == v) for v in (0, 1)]
        for v in (0, 1):
            rectangle(sets[v], sets[1-v], 1, den)
    assert count == unit_count + 2*nbits
    linear = terms

    def contribution(row, col, pairs):
        return sum(weight for (left, right), weight in pairs.items()
                   if left & (1 << row) and right & (1 << col))

    for x, y in product(words, repeat=2):
        h = (x ^ y).bit_count()
        equal = m*int(x == y)
        if n == 4:
            a, b = (x & 3) ^ (x >> 2), (y & 3) ^ (y >> 2)
            equal = overlap*(a == b) + (m-overlap)*(x == y)
        assert equal == m if x == y else 0 <= equal <= beta*m
        if h == 1:
            assert equal == 0
        high = contribution(x, y, unit)
        low = contribution(x, y, linear)
        # The constant coefficient and slope certify every real shift.
        assert low == den*h and high-low == q*equal-den
        if h <= 1:
            assert high == 0

    predicates = 0
    if nbits <= 3:
        # Restrict each support and check both endpoints at every entry.
        full = (1 << len(words))-1
        for yes in range(full+1):
            no = full ^ yes
            for pairs in (unit, linear):
                restricted = {(l & yes, r & no): 0 for l, r in pairs}
                for (l, r), weight in pairs.items():
                    restricted[l & yes, r & no] += weight
                for x in words:
                    for y in words:
                        if (yes >> x) & (no >> y) & 1:
                            assert contribution(x, y, restricted) == contribution(x, y, pairs)
            predicates += 1
    print("N", nbits, "alpha", alpha, "unit copies", unit_count,
          "unit budget", budget, "predicate cuts", predicates)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    joint_checks()
    for nbits, alpha in enumerate((F(1, 16), F(2, 3), F(3, 50), F(1, 16)), start=1):
        cube(nbits, alpha)
