"""Exact inclusion counts for uniform edge matchings in a complete graph."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

def inclusion(v, m, s):
    if s > m:
        return Fraction(0)
    p = Fraction(1)
    for i in range(s):
        p *= Fraction(m-i, comb(v-2*i, 2))
    return p

def disjoint(edges):
    return len({x for e in edges for x in e}) == 2*len(edges)

def exhaust():
    rows = tuples = 0
    for v in range(3, 11):
        edges = list(combinations(range(v), 2))
        for m in range(1, min(v//2, 4)+1):
            cnt = Counter()
            for f in combinations(edges, m):
                if disjoint(f):
                    for s in range(m+1):
                        cnt.update(combinations(f, s))
            for s in range(m+1):
                expected = cnt[()] * inclusion(v, m, s)
                for g in combinations(edges, s):
                    assert cnt[g] == (expected if disjoint(g) else 0)
                    tuples += 1
            rows += 1
    print("uniform matching laws and labelled subsets", rows, tuples)

def ranges():
    cases = 0
    for v in range(5, 121):
        for m in range(1, (v-1)//4+1):
            marginal = Fraction(m, comb(v, 2))
            for s in range(m+2):
                assert inclusion(v, m, s) <= marginal**s
                cases += 1
    # The power bound need not extend to dense draws.
    assert inclusion(4, 2, 2) == Fraction(1, 3) > Fraction(2, 6)**2
    print("sparse inclusion bounds and dense control", cases, 1)

if __name__ == "__main__":
    exhaust()
    ranges()
