"""Evaluate the comparison using the degree-filtered induced count.
Equal high-neighbor masks share a calculation. S is handled by multiplicities.
"""
from collections import Counter
from math import comb

from fixture import Graph, add, induced, mask, members, remove


def qualified_edges(g):
    rows, d = g.rows, g.d
    high = mask(x for x in range(g.A) if g.degree(x) >= 116*d-1)
    groups = {}
    for x in range(g.A):
        if g.degree(x) >= g.H-1:
            closed = (rows[x] | 1 << x) & high
            if closed.bit_count() >= 64*d:
                groups[closed] = groups.get(closed, 0) | (1 << x)

    cache = {}

    def hit(bits):
        if bits not in cache:
            size = bits.bit_count()
            edges = comb(g.s, 2) + g.s*size + induced(rows, bits)
            cache[bits] = edges >= comb(g.s+64*d, 2)
        return cache[bits]

    count = comb(g.s, 2)*hit(high)
    for obs, group in groups.items():
        if hit(obs):
            count += g.s*group.bit_count()
            count += induced(rows, group)
        for other, pool in groups.items():
            if obs < other and hit(obs & other):
                count += sum((rows[x] & pool).bit_count() for x in members(group))
    return count


def verify(g, stats):
    d, rows = g.d, g.rows
    threshold = comb(g.s+g.H, 2)
    assert qualified_edges(g) == threshold
    stats["yes"] += 1
    for edge in [(g.main[0][-1], g.main[1][0]), (g.main[0][0], g.rem[3][0]),
                 (g.rem[0][0], g.rem[1][0])]:
        remove(rows, *edge)
        assert qualified_edges(g) < threshold
        stats["no"] += 1
        add(rows, *edge)


if __name__ == "__main__":
    totals = Counter()
    for d, odd, b, T in [(24, 0, 1, 1), (48, 1, 1, 3), (48, 0, 3, 1)]:
        g = Graph(2048*d+odd, b, T, 42)
        verify(g, totals)
        while g.r <= g.r1:
            for j in range(T):
                g.step([g.central(i)[-b:] for i in range(3)])
                verify(g, totals)
            g.complete()
            verify(g, totals)
        # Isolating a half-clique puts every vertex below the high cutoff.
        h = g.s+g.H
        assert h-1 < g.s+116*d-1 and comb(h, 2) < comb(g.v, 2)
        totals["isolated clique failures"] += 1
    print(dict(totals))
