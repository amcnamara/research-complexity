"""Finite checks of the window control, not a sample from its large-size regime."""

from itertools import combinations, product
from math import comb


def edges(d):
    return [(i, j) for i in range(d*d)
            for j in ((i+d) % (d*d), (i//d)*d + (i+1) % d)]


def boundary():
    count = 0
    for d in range(3, 7):
        pairs = edges(d)
        for t in range(1, d):
            for sites in combinations(range(d*d), t):
                crossing = sum((i in sites) != (j in sites) for i, j in pairs)
                assert crossing**2 >= 4*t
                count += 1
    print("torus boundary tests", count)


def overlap():
    count = 0
    for r in range(2, 6):
        d = 3*r
        win = [{((i//d+a) % d)*d + (i+b) % d for a, b in product(range(r), repeat=2)}
               for i in range(d*d)]
        common = [win[i] & win[j] for i, j in edges(d)]
        assert all(len(S) == r*(r-1) for S in common)
        for S in common:
            assert sum(not S.isdisjoint(B) for B in common) <= 8*r*r
            count += 1
    print("adjacent windows", count)


def permutations():
    # The indicator of a k-set is fixed by a specified nonzero translation
    # precisely when the k-set is a union of k/2 whole pairs.
    count = 0
    for n in (4, 8, 16):
        for k in range(1, n):
            masks = [sum(1 << i for i in I) for I in combinations(range(n), k)]
            for h in range(1, n):
                pairs = [(1 << i) + (1 << (i ^ h)) for i in range(n) if i < (i ^ h)]
                observed = sum(all((s & p) in (0, p) for p in pairs) for s in masks)
                assert observed == (0 if k % 2 else comb(n//2, k//2))
                count += 1
    print("fiber invariance counts", count)


def four_dimensions():
    # Every subset of a four-dimensional binary box. The projections
    # here are along axes, independently of the boundary convention.
    points = tuple(product(range(2), repeat=4))
    total = 0
    for mask in range(1, 1 << len(points)):
        sites = [x for i, x in enumerate(points) if (mask >> i) & 1]
        counts = [len({x[:i]+x[i+1:] for x in sites}) for i in range(4)]
        assert max(counts)**4 >= len(sites)**3
        total += 1
    print("four-dimensional projection tests", total)


if __name__ == "__main__":
    boundary()
    overlap()
    permutations()
    four_dimensions()
