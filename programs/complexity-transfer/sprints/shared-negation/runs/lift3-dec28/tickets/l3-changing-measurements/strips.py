"""Finite checks of common linear data and selection at a new strip.

Use all 3-bit name spaces of dimensions one and two. For the cache test,
the payload is the full 3 by 3 array of independent bits. For the strip
test, earlier requests lie on the graph with zero strip.
"""
from collections import Counter
from itertools import product


def span(values):
    result = {0}
    for v in values:
        if v not in result:
            result |= {v ^ w for w in result}
    return frozenset(result)


def plus(A, B):
    return {a ^ b for a in A for b in B}


def entry(form, name):
    return sum(name << i*3 for i in range(3) if form >> i & 1)


def cache(spaces, stats):
    rows = {V: frozenset(a ^ (b << 3) ^ (c << 6) for a, b, c in product(V, repeat=3))
            for V in spaces | {frozenset({0})}}
    for l in range(512):
        allowed = {0, l}
        own = {V: plus(allowed, rows[V]) for V in spaces}
        columns = span(sum((l >> (3*r+k) & 1) << r for r in range(3)) for k in range(3))
        small = {V: span(entry(p, c) for p in columns for c in V) for V in spaces}
        for V, U in product(spaces, repeat=2):
            common = V & U
            baseline = plus(allowed, rows[common])
            shared = own[V] & own[U]
            assert baseline <= shared
            low = len(columns) <= len(V)*len(U)
            extra = small[V] if low else {0}
            public = plus(baseline, extra)
            assert shared <= public
            stats["cache pairs"] += 1
            stats["strict cache gains"] += baseline != shared
            for name in V-U:
                answers = {entry(p, name) for p in range(8)}
                intersection = answers & public
                assert len(intersection) <= 2*(len(columns) if low else 1)
                stats["directions"] += 1


def strips(spaces, stats):
    units = (1, 2, 4)
    choices = [[V for V in spaces if e in V] for e in units]
    for values in product(range(4), repeat=3):
        P = {i: (values[0] if i & 1 else 0) ^ (values[1] if i & 2 else 0)
             ^ (values[2] if i & 4 else 0) for i in range(8)}
        graph = {i: i + 8*P[i] for i in range(8)}
        old = [set(V) for V in spaces]
        for family in product(*choices):
            current = [{graph[v] for v in V} for V in family]
            chosen = []
            for e, V in zip(units, current):
                W = span(w for U in old+chosen for w in V & U)
                if graph[e] not in W:
                    chosen.append(V)
            dictionary = {0} | {y >> 3 for U in chosen for y in U}
            for e, V in zip(units, current):
                W = span(w for U in old+chosen for w in V & U)
                assert graph[e] in W
                pieces = {0} | {y >> 3 for U in chosen for y in V & U}
                assert P[e] in plus(pieces, pieces) <= plus(dictionary, dictionary)
                stats["two pieces needed"] += P[e] not in pieces
            stats["families"] += 1
            stats["selected"] += len(chosen)


if __name__ == '__main__':
    totals = Counter()
    groups = {span([a,b]) for a,b in product(range(1, 8), repeat=2)}
    assert len(groups) == 14
    cache(groups, totals)
    strips(groups, totals)
    print(dict(totals))
    assert len(totals) == 6 and min(totals.values()) > 0
