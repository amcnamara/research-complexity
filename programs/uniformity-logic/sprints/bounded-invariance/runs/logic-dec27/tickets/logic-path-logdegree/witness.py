"""Build a finite example on a supplied branch. No search for computations."""
from collections import defaultdict
from itertools import product
from random import Random
from compiler import Gate, moving, stationary
from fixtures import history


def build(a, m, choice=None, additional=None):
    p, h, side = a.p, a.h, m**a.a
    assert m >= 4
    tiles = history(a.tiles, side, side, choice or {})
    adj, keys, roles = [], {}, defaultdict(list)

    def node(name=None, role=None):
        v = len(adj)
        adj.append(set())
        if name is not None:
            assert name not in keys
            keys[name] = v
        if role is not None:
            roles[role].append(v)
        return v

    def link(i, j):
        assert i != j and j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)

    def tree(start, ends, labels):
        # Work backwards, grouping children into fibers of size at most m.
        current = ends
        for role in reversed(labels):
            higher = []
            for i in range(0, len(current), m):
                u = node(role=role)
                higher.append(u)
                for v in current[i:i+m]:
                    link(u, v)
            current = higher
        assert len(current) <= m
        for u in current:
            link(start, u)

    center = node("center")
    for i, length in enumerate(a.lengths):
        prev = center
        for j in range(1, length+1):
            w = node(("arm", i, j))
            link(prev, w)
            prev = w
    gate = keys["arm", 0, p]
    fixed = node("fixed")
    link(gate, fixed)
    link(keys["arm", 1, p], fixed)
    rows = [node(("I", i)) for i in range(m)]
    cols = [node(("C", i), "columns") for i in range(m)]
    for i, row in enumerate(rows):
        link(gate, row)
        for c in cols[:i+1]:
            link(row, c)

    def value(digits):
        return sum(z*m**j for j, z in enumerate(digits))

    def word(x, y):
        return tuple(u//m**i % m for u in (x, y) for i in range(a.a))

    targets = defaultdict(list)
    for i in range(h+1):
        for tup in product(range(m), repeat=i):
            if i == h:
                x, y = value(tup[:a.a]), value(tup[a.a:])
                assert word(x, y) == tup
                role = a.tags[tiles[y][x]]
            else:
                role = a.prefix[i]
            u = node(tup, role)
            if i:
                link(keys[tup[:-1]], u)
                targets[tup[-1]].append(u)
            else:
                for name in ("left", "right"):
                    link(u, node(name, name))
    for i, u in enumerate(rows):
        tree(u, targets[i], a.wires)
        assert len(adj[u]) == i+3
    for x, y in product(range(side), repeat=2):
        for axis, r, s in [("x", x+1, y), ("y", x, y+1)]:
            if r == side or s == side:
                continue
            out = node((axis, x, y, 0), axis+"o")
            into = node((axis, x, y, 1), axis+"i")
            link(keys[word(x, y)], out)
            link(out, into)
            link(into, keys[word(r, s)])
    assert sum(map(len, roles.values())) <= 9*m**h
    if additional is not None:
        additional(node, link, a, m)
    assert set(roles) <= set(a.roles)
    for i, r in enumerate(a.roles, 1):
        tree(keys["arm", 2, i], roles[r], [None]*(p-i))
    assert max(map(len, adj)) == m+3 and all(adj)
    assert len(adj) <= a.bound(m)
    return adj, keys, roles


def relabel(adj, n, seed):
    # The last n-len(adj) vertices before permutation are isolates.
    labels = list(range(n))
    Random(seed).shuffle(labels)
    assert len(labels) >= len(adj)
    edges = [set() for _ in range(n)]
    for i, row in enumerate(adj):
        edges[labels[i]] = {labels[j] for j in row}
    return edges, labels


if __name__ == "__main__":
    for tiles, a, m in [(stationary(), 1, 4), (stationary(), 1, 10),
                        (stationary(), 2, 4), (moving(), 1, 5)]:
        p = Gate(tiles, a)
        g, keys, roles = build(p.layout, m)
        print("power, m, live, degree, lower size", a, m, len(g), max(map(len, g)), 2**(m+2))
