"""Sanity checks for the source-free orientation transfer. No proof search."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def crown(r):
    # K_{r,r} minus a perfect matching. Integer division by r gives the bank.
    nodes = tuple(range(2*r))
    edges = tuple((a, r+b) for a in range(r) for b in range(r) if a != b)
    pairs = tuple(combinations(range(r), 2))
    adjacent = {frozenset(e) for e in edges}
    cycles = set()
    # An induced cycle has h vertices in each bank, with at least h-1 neighbors
    # in the opposite bank. Thus h=2 or 3.
    for h in (2, 3):
        for rows, cols in product(permutations(range(r), h), repeat=2):
            if min(rows) != rows[0]:
                continue
            p = tuple(z for a, b in zip(rows, cols) for z in (a, r+b))
            w = tuple(zip(p, p[1:]+p[:1]))
            if not all(frozenset(e) in adjacent for e in w):
                continue
            if sum(frozenset(e) in adjacent for e in combinations(p, 2)) != len(w):
                continue
            cycles.add(w)
    source_free = active = 0
    for bits in product((False, True), repeat=len(pairs)):
        T = {e if b else e[::-1] for e, b in zip(pairs, bits)}
        G = {(u, v) if (u % r, v % r) in T else (v, u) for u, v in edges}
        missing = set(range(r)) - {j for i, j in T}
        assert set(nodes) - {j for i, j in G} == missing | {r+i for i in missing}
        if missing:
            continue
        source_free += 1
        hits = [c for c in cycles if set(c) <= G]
        assert hits
        for c in hits:
            projected = {(i % r, j % r) for i, j in c}
            assert projected <= T
            # All new comparisons used by a fan are incident to a covered vertex.
            for mask in range(1 << r):
                cover = {i for i in range(r) if mask >> i & 1}
                if any(not ({i, j} & cover) for i, j in projected):
                    continue
                assert any((u, v) in T and (v, w) in projected and (w, u) in T
                           for u in cover for v, w in projected)
            active += 1
    return len(cycles), source_free, active


def weight(r, m, size):
    # A fixed matching. Condition on exactly i matched pairs wholly inside,
    # j with just the required winner inside, and all other pairs outside.
    z = Fraction(r, 3*m)
    result = 0
    for i in range(size+1):
        for j in range(size-i+1):
            left = m - 2*i - j
            if not 0 <= left <= r - 2*size:
                continue
            ways = comb(size, i)*comb(size-i, j)*comb(r-2*size, left)
            result += ways*z**(2*i+j)*Fraction(1, 2**(size-i-j))
    return result/comb(r, m)


if __name__ == "__main__":
    for r in (3, 4, 5):
        print("crown", r, "directed cycles, sourceless inputs, incidences", crown(r))
    checks = 0
    for r in range(9, 37):
        for m in range(3, r//3+1):
            for size in range(r//2+1):
                assert weight(r, m, size) <= Fraction(17, 18)**size
                checks += 1
    print("matching weights", checks)
