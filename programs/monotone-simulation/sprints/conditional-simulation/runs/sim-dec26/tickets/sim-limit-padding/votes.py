"""Finite arithmetic and symmetry tests. Laws are external to the circuit."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial


def edge_action():
    cases = 0
    for v in range(2, 8):
        edges = list(combinations(range(v), 2))
        counts = {e: dict.fromkeys(edges, 0) for e in edges}
        for p in permutations(range(v)):
            for i, j in edges:
                counts[i, j][tuple(sorted((p[i], p[j])))] += 1
        for row in counts.values():
            assert set(row.values()) == {factorial(v) // len(edges)}
            cases += len(row)
    return cases


def corrected():
    cases = 0
    for t in range(9):
        for word in product([0, 1], repeat=t):
            v = sum(word)
            for j in range(t + 1):
                if v == j:
                    assert tuple(int(v - x >= j) for x in word) == tuple(1 - x for x in word)
                for y, branch in product((0, 1), repeat=2):
                    if v == j and branch != y:
                        continue
                    assert (v + y >= j + 1) == (v >= j + 1 or (v >= j and branch == 1))
                    cases += 1
    return cases


def votes():
    cases = 0
    for n in range(1, 35):
        for d in range(1, n + 2):
            for w, f in product(range(n + 1), (0, 1)):
                sliding = [int(i < w or (w <= i < w + d and f)) for i in range(n + d)]
                assert sum(sliding) + n - w == n + d * f
                cases += 1
    return cases


def internal():
    cases = 0
    for k in range(3, 1001):
        v, w = 2 * k, k * k
        n = comb(v, 2)
        assert comb(k, 2) <= w <= comb(v - 1, 2)
        assert n <= 3 * w <= 2 * n
        # Correct the negative literal by the corresponding positive edge.
        # In the internal pair only the complemented star gets a correction.
        source_gap = Fraction(1, 2 * n + 1)
        assert source_gap / 2 - Fraction(1, 4 * v) < 0
        # A positive law with strict success obtained from clique terms.
        terms = comb(v, k)
        p = Fraction(terms - 1, 2 * terms - 1)
        assert (2 * p - 1) == -Fraction(1, 2 * terms - 1)
        assert 2 * (p + (1 - p) / terms) - 1 == Fraction(1, 2 * terms - 1)
        cases += 1
    return cases


if __name__ == "__main__":
    print("edge pairs", edge_action(), "cuts", corrected(),
          "sliding votes", votes(), "guard and strict advantage", internal())
