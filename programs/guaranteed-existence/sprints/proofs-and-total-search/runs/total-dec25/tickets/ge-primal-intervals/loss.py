"""Enumerate deletion sets and all possible Hall obstructions at small sizes."""
from itertools import combinations
from math import comb

from coherent import ranked_size, tournament


def hall(n, q):
    edges = list(combinations(range(n), 2))
    incidence = []
    for v in range(n):
        incidence.append(sum(1 << j for j, e in enumerate(edges) if v in e))
    needs = []
    for size in range(1, n+1):
        for vertices in combinations(range(n), size):
            mask = 0
            for v in vertices:
                mask |= incidence[v]
            needs.append((mask, q*size))
    checked = failures = 0
    for size in range(n-q+1):
        for sub in combinations(range(len(edges)), size):
            erase = sum(1 << i for i in sub)
            obstruction = any((mask & ~erase).bit_count() < req for mask, req in needs)
            assert obstruction == (size == n-q and any(erase & ~v == 0 for v in incidence))
            checked += 1
            failures += obstruction
    assert failures == n*comb(n-1, n-q)
    print(n, q, "edge sets", checked, "star exceptions", failures)


def upper(n, q):
    labels = tuple(range(n))
    a = labels[:n-q+1]
    checked = 0
    for bits in range(1 << comb(n, 2)):
        t = tournament(labels, bits)
        if all(sum(y == v for _, y in t) >= q for v in labels):
            assert ranked_size(a, t) >= 3
            checked += 1
    print(n, q, "high-loss assignments", checked)


if __name__ == "__main__":
    for n in range(5, 8):
        for q in range(1, (n-3)//2+1):
            hall(n, q)
            if n <= 6:
                upper(n, q)
    for q in range(1, 25):
        n = 2*q+3
        for m in (n, n+1, 3*n):
            assert all(2*(m-q) <= t*(2*m-t-1-2*q) for t in range(2, m+1))
    print("incidence estimates passed")
