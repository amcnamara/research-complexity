"""Smallest matched WIDTH formula, with each possible collision count.
Replay port feasibility by projections of the private truth tables.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import comb

from pairs import C


def host(q):
    # WIDTH's eight cyclic positions at each grid point, with four
    # forward shear ports and four inverse ports, numbered 4 to 7.
    def port(x, y, i):
        return 8 * (q * (x % q) + y % q) + i

    for x, y in product(range(q), repeat=2):
        for i in range(8):
            yield port(x, y, i), port(x, y, (i+1) % 8)
        for j in range(2):
            yield port(x, y, j), port(x + 2*y + j, y, j+4)
            yield port(x, y, j+2), port(x, y + 2*x + j, j+6)


def clauses(q, r, j):
    incident = defaultdict(list)
    uses = defaultdict(list)
    edges = list(host(q))
    assert len(edges) == len({frozenset(e) for e in edges}) == 12*q*q
    for e, endpoints in enumerate(edges):
        for v in endpoints:
            incident[v].append(e)
    assert set(map(len, incident.values())) == {3}
    assert len(incident) == 8*q*q
    for v in sorted(incident):
        for w in product((0, 1), repeat=3):
            if sum(w) % 2 != int(v == 0):
                for i, e in enumerate(incident[v]):
                    uses[e].append((v, w, i))

    # Default pairs stay at one endpoint. At j distinct incident edges
    # place the two specified occurrences together on the first copy.
    copies = {}
    group = []
    for e, occ in uses.items():
        assert len(occ) == 8
        if e in incident[0][:j]:
            hit = [o for o in occ if sum(o[1]) == o[1][o[2]] == int(o[0] != 0)]
            assert len(hit) == 2
            occ = hit + [o for o in occ if o not in hit]
        for k, o in enumerate(occ):
            copies[o] = ("copy", e, k//2)
        for k in range(4):
            aux = {b: (b, e, k) for b in "tabcd"}
            group.append(aux["c"])
            yield (("copy", e, k), ("copy", e, (k+1) % 4), aux["t"]), (1, 0, 1)
            for scope, word in C.values():
                yield tuple(aux[b] for b in scope), tuple(map(int, word))
    for v, w, i in copies:
        if i == 0:
            yield tuple(copies[v, w, k] for k in range(3)), w
    for i in range(0, len(group), 3):
        yield tuple(group[i:i+3]), (0, 0, 0)
    for i in range(r):
        for u, v in product((0, 1), repeat=2):
            yield (("pad", 0, i), ("pad", 1, (i+u) % r),
                   ("pad", 2, (i+v) % r)), (0, 0, 0)


@lru_cache(None)
def miss_table(test, slots):
    # A star means no test on this particular party.
    return frozenset(tuple(x[i] for i in slots)
                     for x in product((0, 1), repeat=3)
                     if any(t != "*" and t != z for z, t in zip(x, test)))


def replay(j):
    q, r = 3, 2
    h = 8*q*q
    n = 36*h + 3*r
    formula = list(clauses(q, r, j))
    counts = Counter(v for scope, w in formula for v in scope)
    assert len(counts) == n and set(counts.values()) == {4}
    assert len({frozenset(zip(scope, w)) for scope, w in formula}) == len(formula) == 4*n//3
    tested = defaultdict(list)
    full = feasible = adjacent = empty = 0
    for scope, w in formula:
        assert len(set(scope)) == 3
        for split in product(*[((1, 1),) if b else ((0, "*"), ("*", 0)) for b in w]):
            full += 1
            tests = tuple(zip(*split))
            if not all(miss_table(t, ()) for t in tests):
                continue
            feasible += 1
            for old, ot in {z for v in scope for z in tested[v]}:
                adjacent += 1
                common = tuple(v for v in scope if v in old)
                a = tuple(scope.index(v) for v in common)
                b = tuple(old.index(v) for v in common)
                if any(miss_table(t, a).isdisjoint(miss_table(u, b))
                       for t, u in zip(tests, ot)):
                    empty += 1
            for v in scope:
                tested[v].append((scope, tests))
    assert full == 197*h+32*r+1 and feasible == 181*h+24*r-1
    assert empty == 48*h+2*j
    print("j", j, "ports", full, "individually feasible", feasible,
          "overlapping pairs", adjacent, "empty", empty,
          "jointly feasible", comb(feasible, 2)-empty)


if __name__ == "__main__":
    for j in range(4):
        replay(j)
