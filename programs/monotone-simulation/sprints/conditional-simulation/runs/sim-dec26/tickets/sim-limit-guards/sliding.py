"""Finite counts for sliding.md. No source circuits or target oracle required."""
from fractions import Fraction
from itertools import combinations
from math import comb


def orbits(v):
    k = (v+1)//2
    edges = list(combinations(range(v), 2))
    tests = 0
    for adjacent in (True, False):
        full = 2*(v-2) if adjacent else comb(v-2, 2)
        safe = 2*(k-2) if adjacent else comb(k-2, 2)
        partners = {e: [f for f in edges if f != e and
                        bool(set(e) & set(f)) == adjacent] for e in edges}
        assert all(len(row) == full for row in partners.values())
        for K in combinations(range(v), k):
            core = set(combinations(K, 2))
            for e in core:
                assert sum(f in core for f in partners[e]) == safe > 0
                tests += 1
        # All prefixes of the edge list, plus a prefix with edges permuted.
        for order in (edges, edges[::2]+edges[1::2]):
            for w in range(len(order)+1):
                graph = set(order[:w])
                degree = {e: len(graph.intersection(partners[e])) for e in graph}
                retained = [sum(d >= s for d in degree.values())
                            for s in range(1, full+1)]
                negative = sum(not (e in graph and f in graph)
                               for e in edges for f in partners[e])
                assert len(edges)*full == negative + sum(retained)
                tests += 1
    return tests


def balance(n):
    tests = 0
    for d in sorted({1, 2, n//2, n}):
        for w in range(n+1):
            for bit in (0, 1):
                clipped = sum(int(w > i or (i-d < w <= i and bit))
                              for i in range(n+d))
                assert clipped + n-w == n+d*bit
                for safe_fraction in (Fraction(1, 7), Fraction(1, 2), Fraction(1)):
                    bonus = safe_fraction*d
                    total = 2*n + bonus
                    for keep in (Fraction(3, 4), Fraction(1)):
                        yes = n + bonus*bit*keep
                        signed = (2*bit-1)*(2*yes-total)
                        assert signed >= bonus/2
                        tests += 1
    return tests


if __name__ == "__main__":
    print("partner counts and sums", sum(map(orbits, range(7, 14))))
    print("balance and margin", sum(balance(comb(v, 2)) for v in range(7, 33)))
