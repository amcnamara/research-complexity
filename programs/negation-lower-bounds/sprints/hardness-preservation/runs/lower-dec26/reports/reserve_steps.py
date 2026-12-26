"""Exact finite checks for the reserve law and the amortized step."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


def subsets(pool, size):
    return map(frozenset, combinations(sorted(pool), size))


def refills():
    laws = terms = 0
    for m in range(1, 10):
        space = frozenset(range(m))
        for s in range(m + 1):
            outside = space - frozenset(range(s))
            for r in range(m - s + 1):
                mass = defaultdict(Fraction)
                for shadow in subsets(space, r):
                    kept = shadow & outside
                    fresh = outside - kept
                    need = r - len(kept)
                    prob = Fraction(1, comb(m, r) * comb(len(fresh), need))
                    for extra in subsets(fresh, need):
                        mass[kept | extra] += prob
                        terms += 1
                assert len(mass) == comb(m - s, r)
                assert set(mass.values()) == {Fraction(1, comb(m - s, r))}
                laws += 1
    return laws, terms


def exteriors():
    # Enumerate an ordered pair of disjoint reserves with an initial
    # background. Check uniformity of both exteriors given the live set.
    laws = terms = 0
    for m in range(5, 10):
        for s in range(1, m - 2):
            outside = frozenset(range(s, m))
            for r in range(1, (m - s - 1) // 2 + 1):
                for f in range(1, m - s - 2*r + 1):
                    counts = defaultdict(lambda: defaultdict(int))
                    for b in subsets(outside, f):
                        for first in subsets(outside - b, r):
                            for second in subsets(outside - b - first, r):
                                counts[0, first][b] += 1
                                counts[1, second][b | first] += 1
                                terms += 1
                    for (i, reserve), law in counts.items():
                        assert len(law) == comb(len(outside - reserve), f+i*r)
                        assert len(set(law.values())) == 1
                        laws += 1
    return laws, terms


def steps():
    # On each move the toy seed needs two of four original positions.
    # Use total weight as the score. A block ends with one extra fill.
    paths = 0
    for order in product(range(4), repeat=6):
        seed = frozenset(range(4))
        x = seed
        used = 0
        for j, choice in enumerate(order):
            live = sorted(seed & x)
            z = live[choice % len(live)]
            y = (x - {z}) | {4 + j}
            assert len(y) == len(x)
            if len(seed & y) >= 2:
                x = y
                used += 1
            else:
                x = y | {z}
            if j % 2:
                x |= {10 + j}
            assert len(x) + len(seed) >= len(seed) + j + 1 + len(seed & x)
        assert used == 2 and len(x) == 11
        paths += 1
    return paths


if __name__ == "__main__":
    print("refill laws and terms", *refills())
    print("exterior laws and terms", *exteriors())
    print("step histories", steps())
