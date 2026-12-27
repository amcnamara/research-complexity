"""Check the selector on two parallel edges and one subdivided edge.

Every bit of a Python integer stands for one assignment to all Bob cells.
Build the graph and the two possible column values before iterating addresses.
"""
from collections import Counter
from itertools import combinations, product

source = [(0, 1), (0, 1), (0, 2), (1, 2)]
stars = [[e for e, pair in enumerate(source) if v in pair] for v in range(3)]


def check(q):
    ncols = 1 << (q * len(source))
    ones = (1 << ncols) - 1
    cells = [[sum(1 << b for b in range(ncols) if (b >> (q*e + i)) & 1)
              for i in range(q)] for e in range(len(source))]
    clones = [[(v, t) for t in product(range(q), repeat=len(stars[v]))] for v in range(3)]
    graph = {}

    def link(x, y, value):
        edge = frozenset((x, y))
        assert len(edge) == 2 and edge not in graph
        graph[edge] = (0, value)
        return edge

    def address(clone, e):
        v, t = clone
        return t[stars[v].index(e)]

    # A separate chain per port, with one attachment for each compatible
    # opposite clone. A selected cable uses just a prefix of each chain.
    cables = {}
    for e, (u, v) in enumerate(source):
        ends = {}
        for x, y in ((u, v), (v, u)):
            for a in clones[x]:
                val = cells[e][address(a, e)]
                prev, prefix = a, []
                for b in clones[y]:
                    if address(a, e) == address(b, e):
                        cur = ("port", e, a, b)
                        prefix.append(link(prev, cur, val))
                        ends[a, b] = cur, tuple(prefix)
                        prev = cur
        for (a, b), (left, h) in ends.items():
            if a[0] != u:
                continue
            right, k = ends[b, a]
            mid = link(left, right, cells[e][address(a, e)])
            cables[e, a, b] = set(h + (mid,) + k)

    root = ("root",)
    prev, prefix = root, []
    charge = {}
    for a in clones[2]:
        cur = ("charge", a)
        prefix.append(link(prev, cur, ones))
        charge[a] = set(prefix) | {link(cur, a, ones)}
        prev = cur

    degree = Counter(x for edge in graph for x in edge)
    assert max(degree.values()) == 3
    assert len(degree) + len(graph) <= 30 * len(stars) * q**5
    assert any(p & r for p, r in combinations(cables.values(), 2))
    for row in product(range(q), repeat=len(source)):
        selected = [(v, tuple(row[e] for e in star)) for v, star in enumerate(stars)]
        active = charge[selected[2]].copy()
        expected = Counter({selected[2]: ones})
        for e, (u, v) in enumerate(source):
            path = cables[e, selected[u], selected[v]]
            assert not active & path
            active |= path
            for w in (u, v):
                expected[selected[w]] ^= cells[e][row[e]]
        actual = Counter({root: ones})
        for edge, table in graph.items():
            bit = table[edge in active]
            for x in edge:
                actual[x] ^= bit
        assert all(actual[x] == expected[x] for x in degree)
    print(q, "addresses,", len(degree), "vertices,", len(graph), "edges,",
          q**len(source) * ncols, "input pairs")


if __name__ == "__main__":
    for q in (2, 3):
        check(q)
