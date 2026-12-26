"""Exact finite checks of the conditioning argument. No floating-point logs."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def check_clique_ballot(w, numer, denom):
    """Enumerate a small majority with two disjoint two-bit ANDs as failure votes."""
    edges = list(combinations(range(w), 2))
    Q = len(edges)
    index = {edge: i for i, edge in enumerate(edges)}
    forbidden = [sum(1 << index[e] for e in combinations(T, 2))
                 for T in combinations(range(w), (w + 1)//2)]
    sums = [0, 0, 0, 0, 0]
    per_edge = [0] * Q
    per_count = [0] * (Q + 1)
    for z in range(1 << Q):
        s = z.bit_count()
        pz = numer**s * (denom-numer)**(Q-s)
        event = all(z & mask for mask in forbidden)
        if event:
            sums[0] += pz
            sums[1] += s * pz
        def reject(y):
            return int((y & 3 == 3) + (y & 12 == 12) + event >= 2)
        labeled_total = 0
        for y in range(16):
            h = y.bit_count()
            py = numer**h * (denom-numer)**(4-h)
            if reject(y):
                labeled_total += py
                sums[2] += py * pz
                sums[3] += py * pz * s
                sums[4] += py * pz * sum((y >> i & 1) * (1-reject(y ^ (1 << i)))
                                           for i in range(4))
        per_count[s] += labeled_total
        for i in range(Q):
            per_edge[i] += (z >> i & 1) * pz * labeled_total
    q = F(numer, denom)
    a = q*q
    D = 2*a*(1-a)
    C, SE = (F(x, denom**Q) for x in sums[:2])
    R, SF, tree = (F(x, denom**(4+Q)) for x in sums[2:])
    assert R == a*a + D*C
    assert SF == a*a * Q*q + D*SE
    assert tree == 4*a * (a*(1-C) + (1-a)*C)
    assert len(set(per_edge)) == 1 and sum(per_edge) == sums[3]
    assert SF >= Q*q*R
    levels = [F(y, comb(Q, s)*denom**4) for s, y in enumerate(per_count)]
    assert levels == sorted(levels)
    print("HC check", w, q, (1 << (4+Q)), "words")


def finite_gap():
    """An exact strict exclusion on a synthetic edge-transitive ballot."""
    Q, group, d = 128, 16, 20
    assert Q % group == 0
    a = F(1, 2**d)
    b = F(1, 2**group)
    C = 1 - (1-b)**(Q//group)
    D = 2*a*(1-a)
    R = a*a + D*C
    cap = 2*d*a * (a*(1-C) + (1-a)*C) / R
    shift = D * (Q*b*(1-b)**(Q//group - 1)/2) / R
    assert cap < 21 and shift < 8
    size = 0
    total = 0
    for s in range(Q, -1, -1):
        n = comb(Q, s)
        size += n
        ratio = F(size, 2**Q)/R
        lower = max(0, (ratio.numerator//ratio.denominator).bit_length()-1)
        assert lower == 0 or 2**lower <= ratio
        assert ratio < 2**(lower+1)
        total += n*(lower + s - Q//2 - 30)
        assert total >= 0, (s, total)
    assert size == 2**Q and 30-shift-cap > 1
    print("synthetic ballot: 129 suffix inequalities, strict gap > 1 bit")


if __name__ == "__main__":
    for vertices in (5, 6):
        for denominator in (2, 4):
            check_clique_ballot(vertices, 1, denominator)
    finite_gap()
