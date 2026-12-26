"""Exact finite controls for balanced partitions and equal count vectors."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial, perm


def equal_counts(word, t):
    return sorted(word[:t]) == sorted(word[t:2*t])


def one_partition():
    laws = 0
    for m in range(2, 9):
        for b in range(2, m+1):
            labels = tuple(i % b for i in range(m))
            cap = [labels.count(i) for i in range(b)]
            hits = Counter()
            for order in permutations(range(m)):
                draw = tuple(labels[i] for i in order)
                for t in range(1, m//2+1):
                    hits[t] += equal_counts(draw, t)
            # Count ordered draws of 2t labels, with identical multiplicities
            # in the two halves. The coefficient counts both orderings.
            coeff = [Fraction(1)]
            for n in cap:
                new = [Fraction(0)] * (len(coeff) + n//2)
                for i, p in enumerate(coeff):
                    for j in range(n//2+1):
                        new[i+j] += p * Fraction(perm(n, 2*j), factorial(j)**2)
                coeff = new
            for t in range(1, m//2+1):
                p = Fraction(hits[t], factorial(m))
                num = coeff[t] if t < len(coeff) else 0
                assert p == num * Fraction(factorial(t)**2, perm(m, 2*t))
                assert p <= factorial(t) * Fraction(max(cap), m-2*t+1)**t
                laws += 1
    return laws


def pairings(pool):
    if not pool:
        yield ()
        return
    x = min(pool)
    for y in sorted(pool - {x}):
        for rest in pairings(pool - {x, y}):
            yield ((x, y),) + rest


def tiny():
    pool = frozenset(range(6))
    parts = list(pairings(pool))
    assert len(parts) == 15
    # One bit per ordered pair of disjoint supports. Intersecting masks
    # counts exactly the simultaneous equalities, including both directions.
    rows = []
    for t in (1, 2, 3):
        for a in combinations(pool, t):
            for b in combinations(pool - set(a), t):
                rows.append((set(a), set(b)))
    masks = []
    for part in parts:
        mask = sum(1 << i for i, (a, b) in enumerate(rows)
                   if all(len(a.intersection(cell)) == len(b.intersection(cell))
                          for cell in part))
        masks.append(mask)
    double = Counter((i & j).bit_count() for i, j in product(masks, repeat=2))
    triple = Counter((i & j & k).bit_count()
                     for i, j, k in product(masks, repeat=3))
    assert double[0] == 0 and triple[0] > 0
    # Direct check of the product-of-three mean for all support sizes.
    direct = sum(x * count for x, count in triple.items())
    expected = sum(sum((mask >> j) & 1 for mask in masks)**3
                   for j in range(len(rows)))
    assert direct == expected
    return sum(double.values()), sum(triple.values()), triple[0]


if __name__ == "__main__":
    print("ordered sampling laws", one_partition())
    print("pairs, triples, triples with no nonempty exchange", *tiny())
