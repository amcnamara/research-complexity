"""Check contact rank steps and common subwords on two finite controls."""
from itertools import combinations, product
from math import comb

from supports import dimension, parity

# Triangle, three paths of order three, free fourth incidence at each
# triangle vertex. The three dummy ends remain outside every group.
edges = [(0, 1), (1, 2), (2, 0)]
for i in range(3):
    root = 3 + 3*i
    edges.extend([(i, root), (root, root+1), (root+1, root+2), (i, 12+i)])

inc = [sum(1 << j for j, e in enumerate(edges) if i in e) for i in range(12)]


def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x-1) & mask


def enabled(i, state, x):
    if i >= 3:
        return not parity(inc[i] & x)
    z = (x >> (3 + 4*i)) & 1
    p = parity(x & inc[i] & 7)
    return (state != -1 or not z) and p ^ (z & (state == 1)) == (i == 0)


def lists(word):
    return [set(x for x in subsets(inc[i])
                if enabled(i, word[i] if i < 3 else None, x)) for i in range(12)]


def boundary(group, local):
    all_edges = cut = 0
    for i in group:
        all_edges |= inc[i]
        cut ^= inc[i]
    return {x & cut for x in subsets(all_edges)
            if all(x & inc[i] in local[i] for i in group)}


def contact_steps():
    words = list(product((-1, 0, 1), repeat=3))
    local = {x: lists(x) for x in words}
    # These groups include every singleton, internal contact, pair
    # of contacts on a main edge, and both types of internal path edge.
    groups = [(i,) for i in range(12)] + [e for e in edges if max(e) < 12]
    cuts = {(x, g): boundary(g, local[x]) for x in words for g in groups}
    for values in cuts.values():
        assert len(values) == 2 ** dimension(values)
    steps = checked = 0
    for x in words:
        for i in range(3):
            if x[i] != -1:
                continue
            for bit in (0, 1):
                y = x[:i] + (bit,) + x[i+1:]
                assert local[x][i] < local[y][i]
                assert len(local[y][i] - local[x][i]) == 4
                steps += 1
                for g in groups:
                    old, new = cuts[x, g], cuts[y, g]
                    assert old <= new
                    assert dimension(new) - dimension(old) == int(i in g)
                    checked += 1
    print("star words, activations, group steps", len(words), steps, checked)


def joint(m=5, p=6):
    cube = range(1 << m)
    tests = misses = balls = 0
    for j, q in combinations(range(p+1), 2):
        h = min(m, q-j)
        radius = h // 2
        sets = [{z for z in cube if (x ^ z).bit_count() <= radius} for x in cube]
        for s in sets:
            assert len(s) == sum(comb(m, i) for i in range(radius+1))
            balls += 1
        for x, y in combinations(cube, 2):
            diff = x ^ y
            if diff.bit_count() > h:
                assert sets[x].isdisjoint(sets[y])
                misses += 1
                continue
            # Pick h positions including all differences. Upper words are
            # represented by the two disjoint sets of fixed zeros and ones.
            free = diff
            for i in range(m):
                if free.bit_count() < h:
                    free |= 1 << i
            assert free.bit_count() == h
            low = ((1 << (m+j+h)) - 1) & ~free
            high = (1 << (m+q)) - 1
            assert low.bit_count() == m+j and high.bit_count() == m+q
            assert low & x == low & y
            for bitset in (x, y):
                assert low & x & ~(high & bitset) == 0
                assert low & ~x & ~(high & ~bitset) == 0
            tests += 1
    print("common predecessors, distant pairs, balls", tests, misses, balls)


if __name__ == "__main__":
    contact_steps()
    joint()
