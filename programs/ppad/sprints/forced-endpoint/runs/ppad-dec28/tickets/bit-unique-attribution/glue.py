"""Finite tests of gluing compatible observations, independent of any reduction."""

from collections import Counter
from itertools import product

from interfaces import rows, solutions, sources


def expand(table, sites):
    return sites.union(*(table[i] for i in sites))


def forced(table, sites):
    arcs = set()
    for i in sites:
        s, p = table[i]
        if s != i:
            arcs.add((i, s))
        if p != i:
            arcs.add((p, i))
    return arcs


def observations(table, extra):
    active = [i for i, row in enumerate(table) if i and row != (i, i)] + [extra]
    assert table[extra] == (extra, extra)
    for mask in range(1 << len(active)):
        sites = {0} | {i for j, i in enumerate(active) if mask >> j & 1}
        yield sites, expand(table, sites), forced(table, sites)


def check():
    k = 5
    red = rows(k, [(0, 1), (1, 2), (2, 6), (6, 16), (17, 7), (7, 18)])
    blue = rows(k, [(0, 1), (1, 2), (2, 19), (19, 3), (4, 20), (20, 5)])
    assert solutions(red) == {16, 17, 18} and solutions(blue) == {3, 4, 5}
    # Without enlargement two disjoint rows demand different successors of 2.
    assert red[6][1] == blue[19][1] == 2 and red[2] != blue[2]
    diff = {i for i in range(32) if red[i] != blue[i]}
    left = list(observations(red, 3))
    right = list(observations(blue, 16))
    counts = Counter()
    collisions = 0
    for (r, re, ra), (b, be, ba) in product(left, right):
        if re & be & diff:
            if not r & b & diff:
                collisions += 1
            continue
        pinned = r | b
        arcs = ra | ba
        partial = rows(k, arcs)
        src = sources(partial)
        snk = solutions(partial) - src
        for sites, table in [(r, red), (b, blue)]:
            assert all(partial[i] == table[i] for i in sites)
        a, c = len(src & pinned), len(snk & pinned)
        counts[a, c] += 1
        arcs.update(zip(sorted(snk - pinned), sorted(src - pinned)))
        t = max(a, c)
        paired = rows(k, arcs)
        assert len(sources(paired)) == t
        assert len(solutions(paired)) == 2*t - 1
        unused = set(range(32)) - re - be
        for _ in range(4 - t):
            i, j = min(unused), max(unused)
            assert i < 16 <= j
            unused -= {i, j}
            arcs.add((i, j))
        final = rows(k, arcs)
        answers = solutions(final)
        assert len(answers) == 7 and min(answers) < 16 <= max(answers)
        for sites, table in [(r, red), (b, blue)]:
            assert all(final[i] == table[i] for i in sites)

    assert set(counts) == set(product(range(1, 4), range(5)))
    assert collisions > 0
    print(f"pairs={len(left)*len(right)} compatible={sum(counts.values())} "
          f"forced count pairs={len(counts)} rejected by enlargement={collisions}")


if __name__ == "__main__":
    assert __debug__, "Assertions must be enabled"
    check()
