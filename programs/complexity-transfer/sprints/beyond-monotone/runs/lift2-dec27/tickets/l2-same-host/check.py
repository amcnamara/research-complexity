"""Finite checks of substitutions and the boundary incidence obstruction."""
from itertools import combinations, product
from math import prod


def vectors(n):
    return product((0, 1), repeat=n)


def dot(mask, word):
    return (mask & word).bit_count() % 2


def parts(n):
    if n == 0:
        yield ()
    for first in range(1, n + 1):
        for tail in parts(n - first):
            yield (first,) + tail


def weighted():
    # For each nonempty row set use ALL columns missing it.
    tests = tight = 0
    for k in range(1, 5):
        points = range(1 << k)
        for blocks in parts(k):
            den = prod((1 << n) - 1 for n in blocks)
            misses = [0] * (1 << (1 << k))
            total = 0
            start = 0
            for n in blocks:
                unit = den // ((1 << n) - 1) * (1 << n)
                for d in range(1, 1 << n):
                    for bit in (0, 1):
                        opposite = sum(1 << x for x in points
                                       if dot(d, x >> start) != bit)
                        total += opposite.bit_count() * unit
                        sub = opposite
                        while sub:
                            misses[sub] += unit
                            sub = (sub - 1) & opposite
                start += n
            limit = len(points) * den
            assert total == limit * sum(1 << n for n in blocks)
            for rows in range(1, len(misses)):
                weight = rows.bit_count() * misses[rows]
                assert weight <= limit
                if weight == limit:
                    tight += 1
                    if len(blocks) == 1:
                        assert rows.bit_count() == 1
                tests += 1
    print("maximal-column rectangles", tests, "tight", tight)


def observations():
    # Components after pinning t edges of a path. Use one boundary bit per vertex.
    tests = 0
    for n in range(1, 7):
        for parts_n in parts(n):
            removed = sum(1 << (sum(parts_n[:j]) - 1)
                          for j in range(1, len(parts_n)))
            incidence = {a ^ (a << 1) for a in range(1 << (n - 1)) if not a & removed}
            start = 0
            for length in parts_n:
                for d in range(1, 1 << length):
                    for bit in (0, 1):
                        for x in range(1 << n):
                            demand = (bit << start) ^ (x & (d << start))
                            assert (demand in incidence) == (dot(x, d << start) == bit)
                            tests += 1
                start += length
    print("zero-observation incidences", tests)


def ports(vertices, edges):
    return [(w, tuple(zip(incident, a))) for w in vertices
            for incident in [tuple(i for i in edges if w in HOST[i])]
            for a in vectors(len(incident))]


def row(domain, x):
    return {(w, a) for w, a in domain if all(x[i] == j for i, j in a)}


def column(domain, charge, tables):
    return {(w, a) for w, a in domain
            if sum(tables[i][j] for i, j in a) % 2 == charge[w]}


V = tuple(range(4))
HOST = tuple(combinations(V, 2))
E = tuple(range(len(HOST)))
ALL = ports(V, E)


def shared_vertices():
    # K4. First retain a spanning star, then its complementary triangle.
    # Also test omitted internal edges and an isolated vertex.
    first = (0, 1, 2)
    cases = [
        (V, first, ()),
        ((1, 2, 3), (3, 4, 5), first),
        ((1, 2, 3), (3, 5), first),
        ((1, 2), (3,), first),
        ((3,), (), first),
        ((0,), (), ()),
    ]
    positives = negatives = clamps = joins = 0
    for vertices, edges, fixed in cases:
        small = ports(vertices, edges)
        for z in vectors(len(fixed)):
            saved = dict(zip(fixed, z))
            cap = {
                (w, a) for w, a in ALL if all(saved.get(i, j) == j for i, j in a)}

            def lift(word):
                return {(w, a) for w, a in cap
                        if w not in vertices or
                        (w, tuple((i, j) for i, j in a if i in edges)) in word}

            if fixed:
                assert lift(set(small)) == cap
                assert cap == {(w, a) for w, a in ALL
                               if (w, tuple((i, j) for i, j in a if i in first))
                               in row(ports(V, first), saved)}
                clamps += 1
            for x in vectors(len(edges)):
                active = dict(zip(edges, x))
                image = lift(row(small, active))
                assert row(ALL, dict.fromkeys(E, 0) | saved | active) <= image <= cap
                positives += 1
            inactive = tuple(i for i in E if i not in edges)
            for c in vectors(len(V)):
                if sum(c) % 2 == 0:
                    continue
                for t in vectors(len(inactive)):
                    offsets = dict(zip(inactive, t))
                    adj = {w: c[w] ^ (sum(v for i, v in offsets.items()
                                          if w in HOST[i]) % 2) for w in V}
                    if all(not adj[w] for w in V if w not in vertices):
                        break
                else:
                    raise AssertionError("exterior offsets missing")
                assert sum(adj.values()) % 2
                for b in product(tuple(vectors(2)), repeat=len(edges)):
                    active = dict(zip(edges, b))
                    table = {i: (v, v) for i, v in offsets.items()} | active
                    image = lift(column(small, adj, active))
                    assert image <= column(ALL, c, table)
                    assert image <= cap
                    negatives += 1

    # Test four pin sets. Independently reconstruct
    # the sliced column on all remaining ports, including isolated vertices.
    for cut in [(0,), (0, 1, 2), (0, 1, 4, 5), E]:
        kept = tuple(i for i in E if i not in cut)
        local = ports(V, kept)
        components = [{w} for w in V]
        for edge in kept:
            hit = [C for C in components if C.intersection(HOST[edge])]
            components = [C for C in components if C not in hit] + [set.union(*hit)]
        for x in vectors(len(cut)):
            pin = dict(zip(cut, x))
            # The slice sees one selected bit per deleted edge. Vary them all.
            for sel in vectors(len(cut)):
                values = dict(zip(cut, sel))
                for c in vectors(len(V)):
                    if sum(c) % 2 == 0:
                        continue
                    adj = {w: c[w] ^ (sum(v for i, v in values.items()
                                          if w in HOST[i]) % 2) for w in V}
                    assert any(sum(adj[w] for w in C) % 2 for C in components)
                    t = {i: (0, 1) for i in kept}
                    for i, v in values.items():
                        t[i] = (v ^ pin[i], v ^ pin[i] ^ 1)
                    sliced = {(w, tuple((i, j) for i, j in a if i in kept))
                              for w, a in column(ALL, c, t)
                              if all(pin.get(i, j) == j for i, j in a)}
                    assert sliced == column(local, adj, t)
                    joins += 1
    print("lifted rows", positives, "lifted columns", negatives,
          "saved caps", clamps, "column slices", joins)


if __name__ == "__main__":
    weighted()
    observations()
    shared_vertices()
