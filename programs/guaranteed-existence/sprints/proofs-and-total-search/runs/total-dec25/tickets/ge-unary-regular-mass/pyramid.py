"""Exhaustive small geometric and projection checks. Standard library only."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod


def vertices(n):
    for h in range(n):
        for j in range(h + 1):
            yield h, j


def cells(m, k, offsets):
    length = 4*k
    start = {v: d*k + 2*i*k + offsets[v] for v in offsets for d, i in [v]}
    labels = {}
    coverage = defaultdict(set)

    def paint(site, name):
        assert labels.setdefault(site, name) == name
        coverage[site].add(name)

    shared = 0
    for (d, i), a in start.items():
        h = length*d
        paint((h, a), (d, i))
        if d == m-1:
            continue
        for right in (0, 1):
            child = d+1, i+right
            # A path formed from the moves, independent of the closed formulas.
            advance = start[child]-a
            assert 0 < advance < length
            moves = [1]*advance + [0]*(length-advance)
            if not right:
                moves.reverse()
            x = a
            for t, dx in enumerate(moves, 1):
                x += dx
                site = h+t, x
                if site in labels and t < length:
                    shared += 1
                paint(site, child)
    return labels, shared


def rays(site, m, k):
    length = 4*k
    d, t = divmod(site[0], length)
    j = site[1]
    if d >= m or (d == m-1 and t):
        return set()
    targets = [(d, j)] if not t else [
        (d, j), (d, j-t), (d+1, j), (d+1, j+length-t)]
    possibilities = set()
    for layer, pos in targets:
        for i in range(layer+1):
            val = pos-layer*k-2*i*k
            if 0 <= val < k:
                possibilities.add(((layer, i), val))
    assert len(possibilities) <= 4
    return possibilities


def implications(labels, m, n):
    assert labels[(0, 0)] == (0, 0)
    # Check all local assignments. None stands for a true constant.
    failures = set()
    for (h, j), v in labels.items():
        d, i = v
        below = {labels.get((h+1, j)), labels.get((h+1, j+1))}
        needed = set() if d == m-1 else {(d+1, i), (d+1, i+1)}
        names = list(({v} | below | needed) - {None})
        assert h < n and 0 <= j <= h
        for bits in product((0, 1), repeat=len(names)):
            x = dict(zip(names, bits))
            x[None] = 1
            if not x[v] and all(x[w] for w in below):
                assert all(x[w] for w in needed)
                failures.add(v)
    assert failures == set(vertices(m))


def verify(m, k):
    length = 4*k
    n = length*(m-1)+1
    names = list(vertices(m))
    options = {p: rays(p, m, k) for p in vertices(n)}
    # Select masks on all rows, plus one transverse panel.
    panels = [[(h, i) for i in range(h+1)] for h in range(n)]
    panels += [[(h, h//2) for h in range(n)], [(0, 0)], []]
    # Compute the exponential moment via exact enumeration of placements.
    weights = [0]*len(panels)
    count = shared = 0
    for choice in product(range(k), repeat=len(names)-1):
        off = dict(zip(names, (0,)+choice))
        lab, together = cells(m, k, off)
        shared += together
        count += 1
        implications(lab, m, n)
        for p, w in lab.items():
            assert any(off[v] == u and w in (v, (v[0]+1, v[1]), (v[0]+1, v[1]+1))
                       for v, u in options[p])
        for a, panel in enumerate(panels):
            weights[a] += 3**len({lab[p] for p in panel if p in lab})
    for total, panel in zip(weights, panels):
        wanted = defaultdict(set)
        for p in panel:
            for seed, u in options[p]:
                wanted[seed].add(u)
        exact = prod(1+26*Fraction(len(vals), k) for seed, vals in wanted.items()
                     if seed != (0, 0))
        if 0 in wanted[(0, 0)]:
            exact *= 27
        assert Fraction(total, count) <= exact <= 27*(1+Fraction(26, k))**(4*len(panel))
    print("side, dilation parameter, embeddings, interior coincidences, panels",
          m, k, count, shared, len(panels))


def row_test(n):
    # Compute exact cell weights of the undiluted path functional by inversion.
    size = 1 << n
    values = [1]*(size-1)+[0]
    for bit in range(n):
        for mask in range(size):
            if not (mask >> bit) & 1:
                values[mask] -= values[mask | (1 << bit)]
    assert sum(values) == 1 and sum(map(abs, values)) == size-1


if __name__ == "__main__":
    for length in range(1, 16):
        row_test(length)
    for args in [(1, 1), (2, 5), (3, 2), (3, 3), (4, 2)]:
        verify(*args)
