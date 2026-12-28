"""Test the last-level change on all label assignments of a small graph.

Positions 1,3 are marked ordinary roots, 2 is the corner, 4,5,6 are
substitutes. They are pendant sites, not actual compiler cells. The
radius-one readings of sites 1 and 2 overlap at a named vertex.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial


def test(fixed):
    n = 12 if fixed else 10
    # Graph positions are independent of the numerical names.
    edges = [(1, 7), (2, 7), (3, 8), (4, 8), (5, 9), (6, 9), (7, 8)]
    if fixed:
        edges.extend([(9, 10), (10, 11)])
    graph = [set() for _ in range(n)]
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
    assert max(map(len, graph)) <= 3
    assert [i for i, ns in enumerate(graph) if not ns] == [0]
    winners = {0, 7, 8, 9, 10, 11} if fixed else {0, 4, 5, 6, 7}
    assert len(winners) == n // 2
    rank = {2: 0, 1: 1, 3: 2}
    swap = {1: 4, 2: 5, 3: 6}
    query = (6, 7, 8) if fixed else (1, 2, 3)
    eligible = set(range(6, 12) if fixed else range(1, 10))

    def labellings():
        if fixed:
            for yes, no in product(permutations(range(7, n)), permutations(range(1, 7))):
                yield (0,) + yes + no
        else:
            for sites in permutations(range(1, n)):
                yield (0,) + sites

    def restricted(records, drop):
        parts = [p for i, p in enumerate(records) if i != drop]
        rows = sorted({r for _, _, _, r, _ in parts if r is not None})
        return tuple((x, role, win, -1 if r is None else rows.index(r), ball)
                     for x, role, win, r, ball in parts)

    delta = [Counter() for _ in query]
    seen = Counter()
    corner_delta = Counter()
    vote_delta = Counter()
    original = Counter()
    changed = 0
    total = 0
    # Every cube contributes its sign at a placement, with no overlaps.
    signs = {}
    for base in permutations(rank):
        for bits in product((0, 1), repeat=3):
            pos = tuple(swap[u] if b else u for b, u in zip(bits, base))
            assert pos not in signs
            signs[pos] = (-1) ** sum(bits)
    assert len(signs) == factorial(3) * 2**3
    for site in labellings():
        total += 1
        pos = tuple(site[x] for x in query)
        sign = signs.get(pos, 0)
        if not sign and set(pos[:2]) != {1, 3}:
            continue
        name = {u: x for x, u in enumerate(site)}

        def reading(x):
            u = site[x]
            role = "corner" if u == 2 else "ordinary" if u in (1, 3) else "other"
            vertices = graph[u] | {u}
            ball = tuple(sorted((name[v], tuple(sorted(name[w] for w in graph[v] & vertices)))
                                for v in vertices))
            return x, role, u in winners, rank.get(u), ball

        records = list(map(reading, query))
        if sign:
            changed += 1
            assert 1 + sign >= 0 and 1 - sign >= 0
            for i in range(3):
                delta[i][restricted(records, i)] += sign
        if set(pos[:2]) == {1, 3}:
            e = restricted(records, 2)
            seen[e] += 1
            # Each possible new name uses its own top law. A visible
            # neighbour is already constrained even when it was not queried.
            for y in eligible - set(query[:2]):
                coeff = signs.get((*pos[:2], site[y]), 0)
                original[e] += int(site[y] == 2)
                corner_delta[e] += coeff * int(site[y] == 2)
                vote_delta[e] += coeff * int(site[y] in winners)
    assert total == (factorial(5) * factorial(6) if fixed else factorial(9))
    assert changed and seen and all(not any(row.values()) for row in delta)
    for key, mass in seen.items():
        scale = Fraction(1, mass)
        assert scale * original[key] == 1
        for direction in (-1, 1):
            assert 1 + scale * direction * corner_delta[key] == 1 + direction
            assert scale * direction * vote_delta[key] == (0 if fixed else -direction)
    print("fixed" if fixed else "scalar", "assignments", total, "changed", changed,
          "deletion cells", sum(map(len, delta)), "tested parents", len(seen))


if __name__ == "__main__":
    test(True)
    test(False)
