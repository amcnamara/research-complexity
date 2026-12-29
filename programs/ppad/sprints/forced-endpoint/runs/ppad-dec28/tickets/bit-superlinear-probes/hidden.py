"""Synthetic checks for guessing movement times and reusing a setup."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
from random import Random

import clocks


def permuted(k):
    b, a, bottom = k*k, k//8, k//2
    m, levels, rows = clocks.layout(k, True)
    low = list(range(bottom, 3*k//4+1))
    labels = [x for i in low for x in levels[0, i][1:b+1]]
    targets = labels.copy()
    Random(452+k).shuffle(targets)
    rename = dict(zip(labels, targets, strict=True))

    def new(x):
        return rename.get(x, x)

    r = {(side, new(x)): (tuple(sorted(new(y) for y in args)), tab)
         for (side, x), (args, tab) in rows.items()}
    assert len(r) == len(rows)
    assert all((len(r[key][0]), r[key][1]) == (len(row[0]), row[1])
               for key, row in rows.items())
    count = Counter(y for args, _ in r.values() for y in args)
    assert max(count.values()) == 2 and max(count) <= m
    by_time = {i: [new(x) for x in group] for (t, i), group in levels.items() if t == 0}
    parts = {i: by_time[i][1:b+1] for i in low}
    expected_time = {x: i for i in low for x in parts[i]}
    assert len(expected_time) == (2*a+1)*b
    # With all unary S names given, low levels are forced in order.
    predecessor = {r[0, x][0][0]: x for x in labels}
    assert len(predecessor) == len(labels)
    col = by_time[bottom-1][1:b+1]
    for i in low:
        col = [predecessor[x] for x in col]
        assert col == parts[i]
    active = set(x for i in by_time for x in by_time[i])
    assert all(clocks.model.value(r[0, x], active.__contains__) for x in labels)
    available = 0
    for i in low[1::2]:
        for j in range(1, b+1):
            original = r[0, by_time[i+1][j]]
            partner = r[0, levels[1, i+1][j]]
            assert original == clocks.model.copy(by_time[i][j])
            assert partner == clocks.model.copy(levels[1, i][j])
            assert clocks.model.value(partner, active.__contains__) == 0
            # At this cut exactly the earlier groups should appear.
            available += 1
    p = 2*a*b
    for width in range(a.bit_length()):
        groups = 1 << width
        assignment = {x: ((i-bottom)//2)*groups//a for x, i in expected_time.items()
                      if i != low[-1]}
        assert Counter(assignment.values()) == {j: p//groups for j in range(groups)}
        # Verify the comparison predictions for every label and bit.
        for x, j in assignment.items():
            for h in range(width-1, -1, -1):
                boundary = ((j >> (h+1))*2+1) << h
                cut = bottom + 2*(boundary*a//groups)-1
                assert cut in low[1::2]
                assert (expected_time[x] > cut) == ((j >> h) & 1)
        for cut in low[1::2]:
            split = [set() for _ in range(groups)]
            for x, g in assignment.items():
                split[g].add(expected_time[x] <= cut)
            mixed = sum(len(s) == 2 for s in split)
            assert mixed <= 1 and (groups != a or mixed == 0)
    print("k, permuted sites, tested outputs", k, len(rename), available)


def guesses():
    # Three levels with two slots. Use two guessed labels, each
    # allowed one of the three times. Count without replacement.
    perms = list(permutations(range(6)))
    for i, j in product(range(3), repeat=2):
        hits = sum(p[0]//2 == i and p[1]//2 == j for p in perms)
        assert hits*6*5 <= len(perms)*2**2
    for a in range(4, 29):
        rad = int(a**0.5/4)
        # The least possible change time anchors the full diameter.
        for level in range(a):
            candidates = [j for j in range(a) if 0 <= j-level <= 2*rad]
            assert len(candidates) <= int(a**0.5)
    # Arbitrary inaccurate strings in a small domain. Count every
    # nearby step, using a nontrivial radius of two.
    for bits in product((0, 1), repeat=12):
        possible = [t for t in range(13)
                    if sum(b != (i >= t) for i, b in enumerate(bits)) <= 2]
        assert len(possible) <= 5
    print("small time guesses and all 4096 length-twelve strings")


def error_codes():
    # Four balanced groups, two labels per group. Predictions at
    # each threshold are allowed to be wrong independently.
    groups = 4
    p = 8
    width = 2
    seeds = 0
    for z in combinations(range(p), 2):
        left = set(range(p))-set(z)
        for o in combinations(left, 2):
            other = left-set(o)
            for tw in combinations(other, 2):
                ordered = z+o+tw+tuple(other-set(tw))
                rank = {x: i//2 for i, x in enumerate(ordered)}
                pred = {(x, j): int(rank[x] >= j) ^ int((3*x+j+seeds) % 7 < 2)
                        for j in range(1, groups) for x in range(p)}
                error = set()
                for x in range(p):
                    h = rank[x]
                    for bit in (1, 0):
                        j = ((h >> (bit+1))*2+1) << bit
                        if pred[x, j] != ((h >> bit) & 1):
                            error.add((x, bit))
                for x in range(p):
                    prefix = 0
                    for bit in reversed(range(width)):
                        j = (prefix*2+1) << bit
                        prefix = prefix*2+(pred[x, j] ^ int((x, bit) in error))
                    assert prefix == rank[x]
                seeds += 1
    assert seeds == comb(8, 2)*comb(6, 2)*comb(4, 2)
    print("balanced assignments", seeds)


if __name__ == "__main__":
    guesses()
    error_codes()
    for n in (8, 16, 32):
        permuted(n)
