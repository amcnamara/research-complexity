"""Finite checks for conditional winner masks, using only integers."""
from itertools import product, combinations
from math import comb


def word(a, x):
    return sum((q >= k) << i for i, (q, k) in enumerate(zip(x, a)))


def boxes(t, n):
    # All subfamilies of a cell, all bank choices.
    vectors = list(product(range(n), repeat=t))
    by_price = [[1 << word(a, x) for a in vectors] for x in vectors]
    unions = [0] * (1 << len(vectors))
    maxima = [0] * len(unions)
    for row in by_price:
        for subset in range(1, len(unions)):
            low = subset & -subset
            used = unions[subset-low] | row[low.bit_length()-1]
            unions[subset] = used
            maxima[subset] = max(maxima[subset], used.bit_count())
    best = {}
    for subset in range(1, len(unions)):
        m = maxima[subset]
        d = m.bit_length()-1
        upper = sum(comb(t, i)*(n-1)**i for i in range(d+1))
        size = subset.bit_count()
        assert size <= upper <= 2**t*n**d
        best[d] = max(best.get(d, 0), size)
    return len(unions)-1, best


def stars():
    # t=2, two groups sharing the same pair of bank inputs.
    # Disjoint stars with a common exterior price. Each free bit
    # is chosen by its sign. Test a translating segment, including ties.
    tested = collisions = ties = 0
    for bank in product(range(4), repeat=2):
        for array in product(range(4), repeat=4):
            gains = [2*bank[i % 2]+1-2*k for i, k in enumerate(array)]
            winner = word(array, bank*2)
            assert all(abs(g) >= 1 for g in gains)
            # Project to the four free singles. Possible vertices are
            # a word plus either endpoint of [0,(1,0,0,1)].
            top = sum(max(g, 0) for g in gains) + max(0, gains[0]+gains[3])
            ties += gains[0]+gains[3] == 0
            loads = {}
            for u in range(16):
                bits = tuple((u >> i) & 1 for i in range(4))
                for v in range(2):
                    point = tuple(bits[i]+v*(i in (0, 3)) for i in range(4))
                    gap = top-sum(g*b for g, b in zip(gains, point))
                    assert gap >= (winner ^ u).bit_count()
                    assert gap or u == winner
                    if point in loads:
                        collisions += 1
                        assert loads[point] == gap
                    loads[point] = gap
                    tested += 1
            assert min(loads.values()) == 0
    return tested, collisions, ties


def supports():
    # Exact zero sets of a two-dimensional row space. Test all 2 by 4
    # matrices with entries in {-1,0,1} and independent rows.
    vectors = list(product(range(-1, 2), repeat=2))
    seen = {}
    cases = 0
    for cols in product(vectors, repeat=4):
        def det(i, j):
            a, b = cols[i]
            c, d = cols[j]
            return a*d-b*c
        label = tuple(det(i, j) != 0 for i, j in combinations(range(4), 2))
        if not any(label):
            continue
        zero = frozenset(i for i, c in enumerate(cols) if c == (0, 0))
        flats = {zero, frozenset(range(4))}
        for i in set(range(4))-zero:
            flats.add(frozenset(j for j in range(4) if det(i, j) == 0))
        assert len(flats) <= (4+1)**2
        assert seen.setdefault(label, flats) == flats
        actual = {frozenset(i for i, (a, b) in enumerate(cols) if a*x+b*y == 0)
                  for x, y in product(range(-2, 3), repeat=2)}
        assert actual == flats
        cases += 1
    return cases, len(seen)


def coarse():
    # Four free bits in two groups, two separate thresholds per bank.
    n, bins = 8, 4
    universe = list(product(range(n), repeat=2))
    facts = 0
    for a in product(range(n), repeat=4):
        approx = tuple(x - (x % (n//bins)) for x in a)
        missed = sum(word(a, x+x) != word(approx, x+x) for x in universe)
        assert missed*n <= len(universe)*sum(u-v for u, v in zip(a, approx))
        facts += len(universe)
    return facts


if __name__ == "__main__":
    print("cell families by dimension and alphabet, maxima by floor log list size")
    for t, n in ((2, 4), (3, 2), (2, 3), (4, 2)):
        print(t, n, boxes(t, n))
    print("translated columns, repeated sums, segment ties", stars())
    print("full rank matrices, minor patterns", supports())
    print("coarsened comparisons", coarse())
