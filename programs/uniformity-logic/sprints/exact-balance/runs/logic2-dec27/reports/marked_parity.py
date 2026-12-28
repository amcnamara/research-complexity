"""Exact controls for the marked parity comparison. Python standard library."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial, perm


def pieces():
    rim = {tuple(sorted((i, (i + d) % 8))) for i in range(8) for d in (1, 4)}
    diamond = set(combinations(range(4), 2)) - {(0, 1)}
    joined = diamond | {(i+4, j+4) for i, j in diamond} | {(0, 4), (1, 5)}
    for edges, bit in ((rim, False), (joined, True)):
        adj = [{j for j in range(8) if tuple(sorted((i, j))) in edges}
               for i in range(8)]
        for i, neighbors in enumerate(adj):
            assert len(neighbors) == 3
            assert any(adj[j] & neighbors for j in neighbors) == bit
            near = neighbors | {i}
            for j in range(8):
                far = {j} | adj[j] | set().union(*(adj[q] for q in adj[j]))
                assert near & far
        copies = Counter(frozenset(tuple(sorted((p[i], p[j]))) for i, j in edges)
                         for p in permutations(range(8)))
        assert len(copies) == 2520 and set(copies.values()) == {16}
    print("Both components have 2520 copies. Triangle and distance tests passed.")


def exhaustive():
    # Split 16 positions into two fixed blocks. Choose all name sets.
    # Observing the kinds of the touched blocks gives a richer observation
    # than the signs alone. Sum over all four ordered pairs of kinds.
    total = Counter()
    detected = Counter()
    for mask in range(1 << 16):
        k = mask.bit_count()
        hit = [i for i in range(2) if (mask >> (8*i)) & 255]
        signs = Counter()
        for kind in product((0, 1), repeat=2):
            signs[tuple(kind[i] for i in hit)] += (-1)**sum(kind)
        advantage = sum(v for pattern, v in signs.items() if sum(pattern) % 2 == 0)
        assert advantage == sum(abs(v) for v in signs.values()) // 2
        assert advantage == 2 * (len(hit) == 2)
        total[k] += 2
        detected[k] += advantage
    for k in range(17):
        assert total[k] == 2 * comb(16, k)
        assert detected[k] == 2 * (comb(16, k) - 2 * comb(8, k) + (k == 0))
    print("All 65536 two-block name placements passed.")


def general():
    counts = [1]
    trials = 0
    for m in range(1, 33):
        new = [0] * (8*m + 1)
        for k, count in enumerate(counts):
            for j in range(1, 9):
                new[k+j] += count * comb(8, j)
        counts = new
        if m % 2:
            continue
        n = 8*m
        for k, num in enumerate(counts):
            direct = sum((-1)**j * comb(m, j) * comb(n-8*j, k)
                         for j in range(m+1))
            assert num == direct
            assert (num == 0) == (k < m)
            assert (num == comb(n, k)) == (n-k < 8)
            trials += 1
        assert counts[m] == 8**m
        scale = factorial(n) // (16**m * factorial(m))
        for k in range(m+1):
            signed = scale * sum((-1)**i * comb(m, i) * perm(8*i, k)
                                 for i in range(m+1))
            per_tuple = 0 if k < m else factorial(7*m) // 2**m
            assert signed == per_tuple * perm(n, k)
        # The maximal excess is half the absolute sum over vote patterns.
        assert (scale * 2**(m-1)) * counts[m] == (
            comb(n, m) * factorial(7*m) // 2)
    print(trials, "coverage counts and 16 even component totals passed.")


if __name__ == "__main__":
    pieces()
    exhaustive()
    general()
