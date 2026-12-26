"""Finite checks for the panel-side positive tests, including collisions."""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt

from graphs import all_subsets, edges, pair

UNIVERSAL = (0, 1, 2)
GROUPS = ((3, 4), (5, 6), (7,))
PANEL = sum(GROUPS, ())
OUT = (8, 9, 10)
ALL = UNIVERSAL + PANEL + OUT
BASE = edges(UNIVERSAL + PANEL)
CHANGES = edges(OUT) | set().union(*(
    {pair(a, b) for a, b in product(g, f)} for g, f in combinations(GROUPS, 2)))
HOST = BASE - CHANGES
SIZE = 6
CL = [edges(sub) for sub in combinations(ALL, SIZE)]


def compressed(graph, h, color):
    # Test only colors with a nonempty bucket. A slot in an empty
    # bucket disables the corresponding gate.
    degree = {x: sum(x in e for e in graph & CHANGES) for x in OUT + PANEL}
    out_tuples = [()] + [(frozenset([x]),) for x in OUT]
    for k in range(2, isqrt(2*h)+2):
        active = {x for x in OUT if 2 * degree[x] >= k}
        po = sorted({color[x] for x in active})
        for cs in combinations_with_replacement(po, k):
            out_tuples.append(tuple(frozenset(
                x for x in active if x in OUT and color[x] == c) for c in cs))
    for idx, group in enumerate(GROUPS):
        if idx == 0:
            choices = all_subsets(group)
        else:
            choices = (s for s in all_subsets(group) if s)
        for exact in choices:
            for r in range(1+isqrt(2*h) if exact else 1):
                active = {x for x in PANEL if 2 * degree[x] >= r}
                pp = sorted({color[x] for x in active})
                for cs in combinations_with_replacement(pp, r):
                    abstract = tuple(frozenset(
                        x for x in active if x in PANEL and x not in group and color[x] == c)
                                     for c in cs)
                    for outsiders in out_tuples:
                        slots = tuple(frozenset([x]) for x in exact) + abstract + outsiders
                        if len(slots) + len(UNIVERSAL) < SIZE or not all(slots):
                            continue
                        if not all(any(pair(x, y) in graph for x in a for y in b)
                                   for a, b in combinations(slots, 2)):
                            continue
                        available = sum(all(any(pair(x, y) in graph for x in a)
                                            for a in slots) for y in UNIVERSAL)
                        if len(slots)+available >= SIZE:
                            return True
    return False


def test():
    colorings = [tuple(x % z for x in ALL) for z in (1, 2, len(ALL))]
    total = yes = collisions = 0
    # Exterior incidences may be arbitrary here. Deliberately allow several
    # outside vertices to participate alongside selector and panel vertices.
    for cut in (0, 1, 2, 3, 5):
        fixed = HOST | {pair(x, y) for x in OUT for y in UNIVERSAL + PANEL
                        if (x*4 + y*3) % 7 < cut}
        for t in range(4):
            for added in combinations(sorted(CHANGES), t):
                graph = fixed | set(added)
                expected = any(q <= graph for q in CL)
                vals = [compressed(graph, 4, col) for col in colorings]
                assert all(vals) == vals[-1] == expected
                collisions += vals[0] and not expected
                yes += expected
                total += 1
    assert 0 < yes < total and collisions
    print("graphs, true, false positives of one collapsed coloring", total, yes, collisions)


if __name__ == "__main__":
    test()
