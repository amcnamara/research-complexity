"""Finite adversarial checks, including actual four-regular scaled hosts."""
from collections import Counter
from itertools import combinations, product
from bisect import bisect_right


def pair_test():
    # K5 has all adjacent pairs. The octahedron also has disjoint stars.
    for n in (5, 6):
        edges = [e for e in combinations(range(n), 2) if n == 5 or e[0]//2 != e[1]//2]
        stars = [[i for i, e in enumerate(edges) if v in e] for v in range(n)]
        assert all(len(star) == 4 for star in stars)
        rows = [[sum(((x >> j) & 1) << k for k, j in enumerate(star))
                 for star in stars] for x in range(1 << len(edges))]
        for a, b in combinations(range(n), 2):
            c = Counter((r[a], r[b]) for r in rows)
            adj = (a, b) in edges
            assert len(c) == (128 if adj else 256)
            for i, j in product(range(16), repeat=2):
                ok = not adj or ((i >> stars[a].index(edges.index((a, b)))) ^
                                 (j >> stars[b].index(edges.index((a, b))))) % 2 == 0
                assert c[i, j] == (len(rows)//len(c) if ok else 0)
        print("uniform pairs", n, len(rows), "assignments", n*(n-1)*128, "pairs")


def links(n):
    # The square of a cycle labelled so each but the last has a later neighbour.
    return sorted({tuple(sorted((i, (i+j) % n))) for i in range(n) for j in (1, 2)})


def host(n, delta, base=20):
    q, d = 2, 4
    A = (4*(d+1)+2)*q**3
    V = 10*A*n+delta
    adj = []
    local = [[] for _ in range(n)]
    remote = [[] for _ in range(n)]
    anchor = []
    owner = {}

    def vertex(side=None, earlier=None):
        v = len(adj)
        adj.append(set())
        if side is not None:
            owner[v] = side
            if earlier is None or side == earlier:
                local[side].append(v)
            else:
                remote[earlier].append(v)
        return v

    def edge(a, b):
        assert a != b and a not in adj[b]
        adj[a].add(b)
        adj[b].add(a)

    def root(leaves, side, earlier=None):
        layer = list(leaves)
        while len(layer) > 1:
            u = vertex(side, earlier)
            edge(layer.pop(), u)
            edge(layer.pop(), u)
            layer.append(u)
        return layer[0]

    def tree(leaves, side):
        edge(root(leaves[:-1], side), leaves[-1])

    # Sockets, tuples, unit trees, cycle cells, and split link cells.
    sockets = {}
    for i in range(n):
        for j in range(d+1):
            sockets[i, j] = {t: vertex(i) for t in product(range(q), repeat=2+int(j > 0))}
        a = vertex()
        anchor.append(a)
        owner[a] = i
        tree(list(sockets[i, 0].values()) + [a], i)

    def cell(i, j, bit, value):
        return [u for t, u in sockets[i, j].items() if t[bit] == value]

    for i, j, x in product(range(n), range(d+1), range(q)):
        tree(cell(i, j, 0, x) + cell(i, (j+1) % (d+1), 1, x), i)
    socket = [1]*n
    for i, j in links(n):
        for x in range(q):
            edge(root(cell(i, socket[i], 2, x), i, i),
                 root(cell(j, socket[j], 2, x), j, i))
        socket[i] += 1
        socket[j] += 1
    assert socket == [d+1]*n
    N = len(adj)
    r = sum(4-len(s) for s in adj)
    assert r == N+2*n and N == 116*n
    e = 2*(V-N-r) % 5
    isolates = (V-N-r-8*e)//5
    iso = [vertex() for _ in range(isolates)]
    ends = []
    for _ in range(e):
        ends += [vertex(), vertex()]
        edge(*ends[-2:])
    core = len(adj)
    R = V-core
    ell = R//(base+1)
    a = (R-base*ell)//2
    assert (ell+1)//2 <= a <= ell
    extra = set((list(range(0, ell, 2))+list(range(1, ell, 2)))[:a])
    boundaries = []
    slots = []
    for i in range(ell):
        c = [vertex() for _ in range(base+2*(i in extra))]
        for u, v in zip(c, c[1:]+c[:1], strict=True):
            edge(u, v)
        h = (len(c)-d)//2
        for j in range(h):
            edge(c[d+j], c[d+j+h])
        slots.append(c[:d])
        boundaries.append(len(adj)-core)
    for i, j in links(ell):
        edge(slots[i].pop(), slots[j].pop())
    assert len(adj) == V and all(not s for s in slots)
    assert all(len(s) == 3 for s in adj[core:])

    def end(p):
        return boundaries[bisect_right(boundaries, p)]

    def fits(p):
        return end(p) >= p+3

    incoming = Counter(owner[x] for block in remote for x in block)
    master = []
    s = 0
    for i in range(n):
        l, m = local[i], remote[i]
        s += incoming[i]
        if i+1 < n:
            assert len(m) >= 2
            p = end(s)-1-s
            h = next(j for j in range(3) if fits(len(master)+j+p))
        else:
            p = next(j for j in range(5) if fits(s+j) and fits(len(master)+j))
            h = 0
        assert p <= len(l)
        master.extend(m[:h]+l[:p]+[anchor[i]]*3+l[p:]+m[h:])
        s += len(l)+3
    assert s == len(master) == r
    ordered = sorted(master, key=owner.get)
    assert Counter(master) == Counter({v: 4-len(adj[v]) for v in range(N)})
    filler = [x for v in iso+ends for x in [v]*(4-len(adj[v]))]
    lost = sum((p-r) % 4 != 0 for p in boundaries if r < p < r+4*isolates)
    assert abs(lost-2*isolates/(base+1)) <= 2*base
    counts = []
    for order in (ordered, master):
        for j, v in enumerate(order+filler):
            edge(core+j, v)
        assert all(len(s) == 4 for s in adj)
        by_vertex = [sum(y in adj[x] for x, y in combinations(neighbours, 2))
                     for neighbours in adj[:core]]
        assert sum(by_vertex[v] for v in iso) == 3*isolates-lost
        assert sum(by_vertex[v] for v in anchor) == (n+1 if order is ordered else 2*n)
        triangles = sum(len(adj[x] & adj[y]) for x in range(V) for y in adj[x])//6
        assert triangles == sum(by_vertex)
        counts.append(triangles)
        for j, v in enumerate(order+filler):
            adj[v].remove(core+j)
            adj[core+j].remove(v)
    assert counts[1]-counts[0] == n-1
    print("scaled pair", V, "filler edges", e, "triangles", *counts, "gap", n-1)


if __name__ == "__main__":
    pair_test()
    for delta in range(5):
        host(15, delta)
    host(31, 301, 60)
