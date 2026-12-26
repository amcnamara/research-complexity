"""Projected integer arrays, counted once per optional vector, with the
total extended back to zero by finite differences. No geometric
triangulation or sign table is used to compute these values.
"""

from collections import Counter
from itertools import permutations
from math import comb

from geometry import Square, bits, subsets


def projected(pm, optional):
    edges = list(bits(optional))
    return {tuple(int(b & p != 0) for b in edges) for p in pm}


def audit(n):
    sq = Square(n)
    pm = [sum(1 << (n*i+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    # At most (n-1)^2 independent entries in a square with fixed margins.
    degree = (n-1)**2
    count = labelled = 0
    cancellations = 0
    for p, mult in sq.representatives():
        optional = sq.full ^ p
        edges = list(bits(optional))
        steps = projected(pm, optional)
        # Inclusion-exclusion on the Boolean cube for comparison.
        expected = sq.differences(p)
        at_zero = Counter()
        at_next = Counter()
        layer = {(0,)*len(edges)}
        for t in range(1, degree+3):
            layer = {tuple(x+y for x, y in zip(point, step)) for point in layer for step in steps}
            costs = Counter(sum(edge for edge, amount in zip(edges, point) if amount)
                            for point in layer)
            if t == degree+2:
                assert all(at_next[j] == costs[j] for j in subsets(optional))
                break
            for j, v in costs.items():
                at_zero[j] += (-1)**(t-1)*comb(degree+1, t)*v
                at_next[j] += (-1)**(degree+1-t)*comb(degree+1, t-1)*v
        for j in subsets(optional):
            assert at_zero[j] == (-1)**j.bit_count() * expected[j]
            cancellations += bool(at_next[j] and not at_zero[j])
            count += 1
            labelled += mult
    assert labelled == 3**(n*n)
    print("m", n, "cases", count, "labelled", labelled, "zero despite positive counts", cancellations)


if __name__ == "__main__":
    for side in (1, 2, 3):
        audit(side)
