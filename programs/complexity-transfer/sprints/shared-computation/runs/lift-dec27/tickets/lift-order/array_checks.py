"""Finite checks of central-event removal and translated box counting."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def removal():
    # All subsets of the binary three-cube. Use singleton exactness and size two.
    rows = list(product(range(2), repeat=3))
    p = F(1, 4)
    point = {w: (1,) + w for w in rows}
    mean = (2, 1, 1, 1)
    totals = Counter()
    law = {}

    def vector(sample):
        return tuple(sum(point[w][i] for w in sample) for i in range(4))

    for k in range(len(rows)+1):
        for words in combinations(rows, k):
            sample = frozenset(words)
            mass = p**k*(1-p)**(len(rows)-k)
            totals[vector(sample)] += mass
            law[sample] = mass
    assert sum(totals.values()) == 1 and totals[mean] > 0
    ratio = max(totals.values()) / totals[mean]
    # The small example uses its actual peak ratio, with no asymptotic estimate.
    tests = 0
    for designated in law:
        odds = (p/(1-p))**len(designated)
        target = tuple(x-y for x, y in zip(mean, vector(designated)))
        hit, images = F(0), set()
        for sample, mass in law.items():
            if designated <= sample and vector(sample) == mean:
                reduced = sample-designated
                assert reduced not in images and vector(reduced) == target
                assert mass == law[reduced]*odds
                hit += mass
                images.add(reduced)
        assert hit <= odds*totals[target]
        assert hit/totals[mean] <= odds*ratio
        tests += 1
    return tests


def boxes():
    # Four input symbols, two coarse symbols and two prefix positions.
    m, n = 4, 3
    base = [tuple((i+c) % m for c in range(n)) for i in range(m)]
    labels = list(product(range(2), repeat=2))
    shifts = list(product(range(m), repeat=n))
    totals = Counter()
    cases = 0
    for labels_at_row in labels:
        for shift in shifts:
            mapped = []
            for x in base:
                y = tuple((letter+d) % m for letter, d in zip(x, shift))
                mapped.append(tuple(2*c+(letter % 2)
                                    for c, letter in zip(labels_at_row, y)) + (y[2],))
            assert len(set(row[-1] for row in mapped)) == len(base)
            for i, j in combinations(range(n), 2):
                counts = Counter((row[i], row[j]) for row in mapped)
                for a, b in product(range(m), repeat=2):
                    lists = []
                    for pos, target in [(i, a), (j, b)]:
                        def output(x):
                            y = (x+shift[pos]) % m
                            return 2*labels_at_row[pos]+y % 2 if pos < 2 else y
                        lists.append({x for x in range(m) if output(x) == target})
                    assert max(map(len, lists)) <= 2
                    assert counts[a, b] == sum(x[i] in lists[0] and x[j] in lists[1]
                                               for x in base)
                    totals[i, j, a, b] += counts[a, b]
                    cases += 1
    assert set(totals.values()) == {prod(map(len, [base, labels, shifts]))//m**2}
    return cases


if __name__ == "__main__":
    print("central removal tests, inverse box counts", removal(), boxes())
