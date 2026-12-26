"""Finite controls for the two different random restrictions.

Use only exact integer comparisons. These tests assume no signed-law construction.
"""

from itertools import combinations
from math import comb, isqrt


def internal():
    """A fixed matching meets the small block in a hypergeometric sample."""
    tested = 0
    for n in (64, 65, 81, 101, 192, 256, 513, 1024):
        m = isqrt(n)
        for q in range(1, min(n // 2, 90) + 1):
            for k in range(1, min(8, m)):
                # Sum over exact endpoint intersections, scaling by 2^q.
                numer = sum(comb(2*q, a) * comb(n-2*q, m-a) * (1 << min(a, q))
                            for a in range(k+1, m+1))
                # Upper bound (8m/n)^(k+1) (25/32)^q
                assert numer * n**(k+1) * 32**q <= (
                    comb(n, m) * (1 << q) * (8*m)**(k+1) * 25**q)
                tested += 1
    return tested


def outer():
    """Check the union bound simultaneously for all sets of charged triples."""
    n = 6
    triples = list(combinations(range(n), 3))
    # Disjoint enumeration by mask of triples, using inclusion counts by size.
    tested = 0
    for size in (3, 4, 5):
        masks = [sum(1 << j for j, edge in enumerate(triples) if set(edge) <= set(block))
                 for block in combinations(range(n), size)]
        for graph in range(1 << len(triples)):
            count = sum(bool(graph & mask) for mask in masks)
            assert count * comb(n, 3) <= len(masks) * graph.bit_count() * comb(size, 3)
            tested += 1
    return tested


def control():
    """Three parts with cyclic cross-edges and transitive internal edges."""
    for r in range(1, 8):
        def beats(i, j):
            return i < j if i//r == j//r else (j//r - i//r) % 3 == 1
        cycles = sum(beats(i, j) == beats(j, k) == beats(k, i)
                     for i, j, k in combinations(range(3*r), 3))
        assert cycles == r**3
    return 7


if __name__ == "__main__":
    print("matching parameters", internal())
    print("charged triple sets and sizes", outer())
    print("bare-list controls", control())
