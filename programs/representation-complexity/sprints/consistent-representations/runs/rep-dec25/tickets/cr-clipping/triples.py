"""Finite controls for the triple argument and the initial count-strip test."""

from itertools import combinations, permutations, product
from math import comb, gcd, prod


def triple_test():
    even = [x for x in product((-1, 1), repeat=3) if prod(x) == 1]
    maps = set()
    for signs, order in product(even, permutations(range(3))):
        def transform(x):
            return tuple(signs[i] * x[order[i]] for i in range(3))

        perm = tuple(even.index(transform(x)) for x in even)
        maps.add(perm)
        # All monomials of degree up to two agree in sum on the two halves.
        for d in range(3):
            for subset in combinations(range(6), d):
                assert sum(prod(z[i] for i in subset) * prod(x)
                           for x in product((-1, 1), repeat=3)
                           for z in [x + transform(x)]) == 0
    assert maps == set(permutations(range(4)))
    # Project ALL error types onto the even-even grid. A hit set needs
    # at least seven distinct positions, irrespective of multiplicities.
    tests = [{4 * i + j for j in range(4)} for i in range(4)]
    tests += [{4 * i + j for i in range(4)} for j in range(4)]
    tests += [{4 * i + f[i] for i in range(4)} for f in maps]
    covers = [sum(all(not line.isdisjoint(subset) for line in tests)
                  for subset in combinations(range(16), k)) for k in range(8)]
    assert covers[:7] == [0] * 7 and covers[7] > 0
    print(len(maps), "bijections; covers by size 0..7", covers)


def strips(n):
    # Integer intervals in a*i + b*j are strict quadratic thresholds.
    # Pool equal scores before optimizing contiguous intervals.
    grid = [(i, j, comb(n, i) * comb(n, j))
            for i, j in product(range(n + 1), repeat=2)]
    best = 0
    for a, b in product(range(n + 2), repeat=2):
        if gcd(a, b) != 1:
            continue
        for cell in product(range(2), repeat=2):
            bins = {}
            for i, j, w in grid:
                t = a * i + b * j
                value = w if (i % 2, j % 2) == cell else -w
                bins[t] = bins.get(t, 0) + value
            excess = 0
            for t in sorted(bins):
                excess = max(0, excess + bins[t])
                best = max(best, excess)
    assert best == comb(n, n // 2)**2
    return best


if __name__ == "__main__":
    triple_test()
    print("strip maxima, n=3..14", [strips(n) for n in range(3, 15)])
