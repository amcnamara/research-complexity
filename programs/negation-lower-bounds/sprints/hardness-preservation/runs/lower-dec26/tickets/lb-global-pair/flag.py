"""Structural checks of the multipartite incidence construction."""
from itertools import combinations, permutations, product
from math import comb


def flags(n, pattern):
    edges = list(combinations(range(n), 2))
    labels = list(permutations(range(n), 2))
    verts = [(i, "map", a) for i in range(len(edges)) for a in labels]
    verts += [(i, "bit", b) for i in range(len(edges)) for b in (0, 1)]
    verts += [(i, "pin", 0) for i in range(len(edges))]

    def wire(u, v):
        # A nonnegative index is one board input. -1 and -2 are constants.
        i, t, a = u
        j, s, b = v
        if i == j and t == s:
            return -1
        if t == s == "map":
            maps = dict(zip(edges[i], a)), dict(zip(edges[j], b))
            return -2 if all(maps[0][x] == maps[1][x]
                             for x in maps[0].keys() & maps[1].keys()) else -1
        if i == j and t == "map" and s == "bit":
            e = tuple(sorted(a))
            return -2 if b == (pattern >> edges.index(e) & 1) else -1
        if i == j and t == "bit" and s == "pin" and a:
            return i
        return -2

    def lift(u, pi):
        i, t, a = u
        x, y = (pi[x] for x in edges[i])
        j = edges.index(tuple(sorted((x, y))))
        return (j, t, a[::-1] if t == "map" and x > y else a)

    wires = {frozenset([u, v]): wire(u, v) for u, v in combinations(verts, 2)}
    assert sorted(x for x in wires.values() if x >= 0) == list(range(len(edges)))
    pad = len(verts) - 6*len(edges)
    assert pad >= 0
    assert (len(verts) + pad + 1)//2 == 3*len(edges) + pad
    # Also check the odd variant with one extra universal vertex.
    assert (len(verts) + pad + 1 + 1)//2 == 3*len(edges) + pad + 1
    count = 0
    for pi in permutations(range(n)):
        mu = {u: lift(u, pi) for u in verts}
        assert set(mu.values()) == set(verts)
        reindex = [edges.index(tuple(sorted(pi[x] for x in e))) for e in edges]
        for (u, v), e in wires.items():
            assert wires[frozenset([mu[u], mu[v]])] == (e if e < 0 else reindex[e])
            count += 1
    return count


def overlap():
    edges = list(combinations(range(3), 2))
    labels = list(permutations(range(3), 2))
    consistent = set()
    for selection in product(labels, repeat=3):
        maps = [dict(zip(e, a)) for e, a in zip(edges, selection)]
        if all(f[x] == g[x] for f, g in combinations(maps, 2)
               for x in f.keys() & g.keys()):
            consistent.add(selection)
    assert consistent == {tuple(tuple(p[x] for x in e) for e in edges)
                          for p in permutations(range(3))}
    return len(consistent)


if __name__ == "__main__":
    print("consistent triples:", overlap())
    print("wire comparisons:", sum(flags(n, a) for n in (3, 4)
                                  for a in range(1 << comb(n, 2))))
