"""Ordered disagreeing traversal pairs versus balanced labelled graphs."""
from itertools import combinations, permutations
from collections import Counter


def inspect(graph):
    v = set(range(len(graph)))
    iso = {x for x in v if not graph[x]}
    full = {x for x in v if graph[x] == v - {x}}
    # First test. There are two distinct isolates and at least one edge.
    a = iso if len(iso) >= 2 and v - iso else set()
    # Second test. Complete, a clique with one isolate, or a star.
    b = set()
    if full == v:
        b = v
    if len(iso) == 1 and all(v - iso - {x} <= graph[x] for x in v - iso):
        b |= iso
    if len(full) == 1 and all(not (graph[x] & (v - full)) for x in v - full):
        b |= full
    return a, b


def main():
    v = range(4)
    positions = list(combinations(v, 2))
    orders = list(permutations(v))
    profiles = [Counter(), Counter()]
    pairs = [0, 0]
    for bits in range(1 << len(positions)):
        g = [set() for _ in v]
        for j, (x, y) in enumerate(positions):
            if bits >> j & 1:
                g[x].add(y)
                g[y].add(x)
        for j, starts in enumerate(inspect(g)):
            b = len(starts)
            profiles[j][b] += 1
            mass = sum((x[0] in starts) != (y[0] in starts)
                       for x in orders for y in orders)
            assert mass == 2*6**2*b*(4-b)
            pairs[j] += mass
    assert profiles == [{0: 58, 2: 6}, {0: 55, 1: 8, 4: 1}]
    assert all(sum(b*cnt for b, cnt in hist.items()) == 12 for hist in profiles)
    assert pairs == [1728, 1728]
    print("true starts by graph", profiles, "ordered pairs", pairs)


if __name__ == "__main__":
    main()
