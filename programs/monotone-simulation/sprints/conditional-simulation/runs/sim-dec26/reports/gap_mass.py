"""Finite checks for total positive separation. Run with python3 -B."""
from itertools import combinations, permutations, product


def selection():
    profiles = strict = shifts = 0
    for gaps in product(range(-2, 3), repeat=6):
        mass = sum(max(g, 0) for g in gaps)
        interval = max(sum(gaps[i:j]) for i in range(7) for j in range(i, 7))
        assert interval <= mass
        strict += interval < mass
        profiles += 1
        selected = {w: g for w, g in enumerate(gaps, 7) if g > 0}
        for base in range(6):
            assert sum(selected.get(base + j, 0) for j in range(21)) == mass
            shifts += 1
    assert strict
    print(profiles, "profiles,", strict, "strict,", shifts, "translations")


def placement():
    edges = tuple(combinations(range(4), 2))
    triangle = edges[0], edges[1], edges[3]
    star = edges[:3]
    laws = [tuple(map(frozenset, combinations(edges, 3)))]
    for graph in (triangle, star):
        laws.append(tuple(frozenset(tuple(sorted((p[u], p[v]))) for u, v in graph)
                          for p in permutations(range(4))))
    checks = 0
    for e, f, bits in product(edges, edges, product((0, 1), repeat=4)):
        for keep in (0, 1):
            totals = [sum(keep * (bits[int(e in x)] - bits[2 + int(f in x)])
                          for x in law) for law in laws]
            assert all(t * len(laws[0]) == totals[0] * len(law)
                       for t, law in zip(totals, laws))
            checks += 1
    # Opposite edges are simultaneously present only in the uniform slice.
    assert [sum(edges[0] in x and edges[-1] in x for x in law)
            for law in laws] == [4, 0, 0]
    print(checks, "masked differences and one two-edge countercheck")


if __name__ == "__main__":
    selection()
    placement()
