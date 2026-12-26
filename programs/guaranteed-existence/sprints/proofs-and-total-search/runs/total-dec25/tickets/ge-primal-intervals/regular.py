"""Finite tests for regular-only repair mass, all signs handled by exact counts."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def regular(n):
    """Generate each labeled regular tournament once, row by row."""
    r = (n-1)//2
    def fill(i, edges, need):
        if i == n:
            yield edges
            return
        for heads in combinations(range(i+1, n), need[0]):
            remaining = [v-int(j not in heads) for j, v in enumerate(need[1:], i+1)]
            if all(0 <= score <= n-i-2 for score in remaining):
                more = {(i, j) if j in heads else (j, i) for j in range(i+1, n)}
                yield from fill(i+1, edges | more, remaining)
    yield from fill(0, frozenset(), [r]*n)


def terms(n, d):
    vertices = set(range(1, n))
    p = (d-1)//2
    q = d-1-p
    for a in combinations(vertices, p):
        for b in combinations(vertices-set(a), q):
            for u in a:
                for v in b:
                    yield frozenset({(0, i) for i in a} | {(j, 0) for j in b} | {(u, v)})


def test():
    for n, count in [(3, 2), (5, 24), (7, 2640)]:
        tournaments = list(regular(n))
        assert len(set(tournaments)) == len(tournaments) == count
        r = (n-1)//2
        for d in range(3, n+1):
            p, q = (d-1)//2, d//2
            target = r*(r+1)//2*comb(r-1, p-1)*comb(r-1, q-1)
            columns = list(terms(n, d))
            assert len(columns) == len(set(columns)) == comb(2*r, p)*comb(2*r-p, q)*p*q
            assert all(len(e) == d for e in columns)
            assert all(sum(e <= t for e in columns) == target for t in tournaments)
            mass = Fraction(len(columns), target)
            assert mass == Fraction(2*r*comb(2*r, r), (r+1)*comb(n-d, r-p))
            if n <= 5:
                # All positive-probability d-literal patterns, including nonviolations.
                patterns = Counter(e for t in tournaments for e in combinations(sorted(t), d))
                peak = Fraction(max(patterns.values()), count)
                assert peak >= 1/mass
            else:
                peak = "untested"
            print(n, d, "columns", len(columns), "mass", mass, "pattern peak", peak)


if __name__ == "__main__":
    test()
