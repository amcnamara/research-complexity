"""Finite count tests for the two alternatives in result.md (25)-(26)."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def threshold(d):
    for h in range(2*d+1):
        assert h >= d+1 or 2*d-h >= d
    def passes(highs, lost):
        neg = 2*d-highs-lost
        assert neg >= 0
        return highs >= d+1 or neg >= d

    for lost in range(d):
        assert passes(d+1, lost)
    for hit in [0, 1]:
        assert passes(d, hit) == (not hit)


def unguessed(d, n, h, beta):
    # n zeros in a group of 2d, h positions guessed. Missing the other
    # zeros is necessary. Enumerate the lift law for a fixed guess.
    labels = range(2*d)
    guessed = set(range(h))
    ok = sum((1-beta)**len(set(zeros)-guessed)
             for zeros in combinations(labels, n) if guessed <= set(zeros))
    prob = F(ok) / comb(2*d, n)
    if h <= n:
        assert prob == F(comb(n, h), comb(2*d, h)) * (1-beta)**(n-h)
        assert prob <= F(1, 2)**h
    else:
        assert prob == 0
    return prob


def check(d, r, beta):
    z = r*(d-1)
    assert z % 2 == 0
    table = {(n, h): unguessed(d, n, h, beta)
             for n in (d, d-1) for h in range(2*d+1)}
    cases = 0
    for choices in product(table, repeat=r):
        necessary = prod(table[pair] for pair in choices)
        count = sum(h for _, h in choices)
        bound = F(1, 2)**(z//2) if 2*count >= z else (1-beta)**(z//2)
        assert necessary <= bound
        cases += 1
    return cases


if __name__ == "__main__":
    for size in range(2, 8):
        threshold(size)
    print("guess counts", sum(check(3, 3, b) for b in [F(1, 3), F(4, 5)]))
