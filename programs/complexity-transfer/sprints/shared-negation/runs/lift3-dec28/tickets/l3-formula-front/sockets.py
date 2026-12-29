"""Finite controls for sockets.md. No external packages or graph search."""
from functools import cache
from itertools import product, combinations
from math import comb

# A binary toy, with a triangle inside K4. The fourth socket is external.
edges = list(combinations(range(3), 2)) + [(u, 3) for u in range(3)]
around = [[e for e, ends in enumerate(edges) if u in ends] for u in range(4)]


def pick(word, bits):
    return sum(((word >> e) & 1) << j for j, e in enumerate(bits))


@cache
def hull(mask):
    # An odd sum of local binary tuples. Each binary marginal of odd total
    # is a singleton. Thus its label is the XOR of the selected labels.
    possible = {(0, 0)}
    for i in range(mask.bit_length()):
        if mask >> i & 1:
            possible |= {(parity ^ 1, x ^ i) for parity, x in possible}
    return {x for parity, x in possible if parity}


def crossing():
    hits = misses = strict = lifted = columns = 0
    rows = [tuple(1 << pick(x, around[u][:2]) for u in range(3))
            for x in range(8)]
    # All column words of the inner triangle, using each possible new mark.
    forbidden = set()
    for mark, table in product(range(3), range(64)):
        def permission(u):
            offsets = around[u][:2]
            return sum(1 << z for z in range(4)
                       if sum(table >> (2*e + ((z >> j) & 1)) & 1
                              for j, e in enumerate(offsets)) % 2 == (u == mark))
        forbidden.add(tuple(permission(u) for u in range(3)))
    for x in product(range(16), repeat=3):
        # All internal marginal label vectors induced by permitted odd subsets.
        internal = {a for a in range(8)
                    if all(pick(a, around[u][:2]) in hull(x[u]) for u in range(3))}
        if x in forbidden:
            assert not internal
            columns += 1
        for y in range(8):
            # Inside, each crossing is fixed to its sampled label. The logical
            # unit can be at any vertex even if the old one was exterior.
            core = tuple(x[u] << (4 * ((y >> u) & 1)) for u in range(3))
            for exterior in (1 << y, 255):
                old = core + (exterior,)
                marginal = {a for a in range(64)
                            if all(pick(a, around[u]) in hull(old[u])
                                   for u in (3, 0, 1, 2))}
                assert marginal == {a + 8 * y for a in internal}
                hits += bool(marginal)
                misses += not marginal
                if x in rows:
                    z = rows.index(x) + 8 * y
                    assert all(old[u] >> pick(z, around[u]) & 1 for u in range(4))
                    lifted += 1
                if x == (15,)*3:
                    assert all(old[u] != 255 for u in range(3))
                    strict += 1
    print("crossing images yes/no, rows, strict top inclusions, column words",
          hits, misses, lifted, strict, columns)


def reveal():
    # K4, with every possible row-or-top pin pattern. Pinned row disclosures
    # can reveal crossing labels. They must leave all internal labels uniform.
    tests = fibers = 0
    for face in product((-1, 0, 1), repeat=4):
        free = [i for i, b in enumerate(face) if b < 0]
        inner = [i for i, (u, w) in enumerate(edges) if u in free and w in free]
        outside = [i for i in range(6) if i not in inner]
        exposure = {}
        for a in range(64):
            row = tuple(1 << pick(a, around[u]) for u in range(4))
            start = tuple(row[u] if face[u] == 0 else 255 for u in range(4))
            stop = tuple(255 if face[u] == 1 else row[u] for u in range(4))
            assert all(stop[u] & start[u] == stop[u] for u in range(4))
            key = pick(a, outside)
            if key not in exposure:
                exposure[key] = (start, set())
            assert exposure[key][0] == start
            exposure[key][1].add(pick(a, inner))
            tests += 1
        for _, z in exposure.values():
            assert z == set(range(1 << len(inner)))
            fibers += 1
    print("disclosure samples, uniform internal fibers", tests, fibers)


def counts():
    total = 0
    for P in [8, 13, 32, 100, 511]:
        for sockets in (P // 2, P):
            B = 0
            d = 1
            for c in range(sockets + 1):
                B += comb(sockets, c) << c
                while B >= P**(3*d):
                    d += 1
                assert P**(3*(d-1)) <= B
                assert B * P**d < (P**4)**d
                total += 1
            assert B == 3**sockets
    print("exact budgets", total)


if __name__ == "__main__":
    crossing()
    reveal()
    counts()
