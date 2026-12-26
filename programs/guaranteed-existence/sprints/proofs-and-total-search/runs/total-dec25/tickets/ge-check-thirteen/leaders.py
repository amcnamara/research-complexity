"""Placement events with a nonindependent leader set and a uniform tail.
The test uses no asymptotic assumptions about the block size.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial

V = frozenset(range(11))
M = 7
P = Fraction(M, len(V))
LEADERS = [frozenset(s) for s in combinations(V, M)]


def matchings(edges, picked=()):
    if not edges:
        yield picked
    for e in edges:
        rest = [f for f in edges if set(e).isdisjoint(f)]
        yield from matchings(rest, picked + (e,))


def audit(name, edges):
    assert len(set(map(frozenset, edges))) == len(edges)
    tables = {frozenset(z) for z in matchings(edges)}
    tally = Counter()
    for matching in tables:
        ends = frozenset(v for e in matching for v in e)
        q = len(matching)
        assert len(ends) == 2*q
        assert all(x in ends or y in ends for x, y in edges)
        counts = Counter()
        for block in LEADERS:
            S = block & ends
            a = len(S)
            must = frozenset(x for x, y in edges if y in S and x not in ends)
            if must <= block:
                counts[S, must] += 1
            if any(x not in block and y in block for x, y in edges):
                continue
            assert must <= block
            assert not {0, 1, 2} & block or {0, 1, 2} <= block
            internal = [(x, y) for x, y in edges if x in block and y in block]
            assert all(x in S or y in S for x, y in internal)
            assert must == {x for x, y in internal if x not in S and y in S}
            tail = V - block
            tests = [(x, y) for x, y in edges if x in tail and y in tail]
            r = sum(e in matching for e in tests)
            assert r >= q-a
            ok = sum(all(order.index(x) < order.index(y) for x, y in tests)
                     for order in permutations(tail))
            assert not ok or {0, 1, 2} <= block
            tally["tail cycles"] += not {0, 1, 2} & block
            assert ok * 2**r <= factorial(len(tail))
            tally["tail orders"] += ok
            tally["a>q"] += a > q
            tally["j>0"] += bool(must)
            tally["r>0"] += r > 0
        for (S, must), count in counts.items():
            assert Fraction(count, len(LEADERS)) <= P**(len(S)+len(must))
            tally["groups"] += 1
    print(name, len(tables), "maximal matchings", dict(tally))


if __name__ == "__main__":
    tri = [(0, 1), (1, 2), (2, 0)]
    pairs = [(3, 4), (5, 6)]
    audit("outside", tri + pairs + [(7, 0)])
    audit("shared", tri + [(1, 3), (3, 0), (0, 4), (5, 2), (5, 4), (4, 1), (5, 6)])
    audit("disjoint", tri + pairs + [(4, 5), (5, 3), (6, 7), (8, 9), (10, 6)])
    audit("large", tri + [(j, 0) for j in range(3, 11)])
    ends = frozenset([0, 1, 3, 4, 5, 6])
    given = [b for b in LEADERS if b & ends == {0, 1}]
    assert len(given) == 1 and {2, 7} <= given[0]
    print("two mandatory entries given the exact endpoint subset", 1, "vs", P**2)
