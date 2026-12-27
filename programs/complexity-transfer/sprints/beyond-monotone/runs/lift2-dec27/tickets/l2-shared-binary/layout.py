"""Exhaustive witness tests at the generating inputs of the two closures."""
from collections import defaultdict, Counter
from itertools import product


def bit(word, i):
    return word >> i & 1


def layout(blocks, mode):
    adj, role, edges, paths, groups, owners = {}, {}, [], {}, defaultdict(list), {}
    source_edges, incident, roots, top_links = {}, {}, [], set()
    colors, order = {}, []
    counts = Counter()

    def vertex(kind):
        v = len(adj)
        adj[v], role[v] = [], kind
        return v

    def edge(u, v, label=None):
        e = len(edges)
        edges.append((u, v))
        adj[u].append(e)
        adj[v].append(e)
        if label is not None:
            colors[e] = label
        return e

    def tree(items, label):
        u = vertex("top" if label == "top" else "even")
        if len(items) == 1:
            e = edge(u, items[0], label)
            if label == "top":
                top_links.add(e)
        else:
            half = len(items) // 2
            for side in (items[:half], items[half:]):
                edge(u, tree(side, label), label)
        order.append(u)
        return u

    for i, (n, links) in enumerate(blocks):
        source_edges[i] = len(links)
        for v in range(n):
            inc = [e for e, pair in enumerate(links) if v in pair]
            incident[i, v] = inc
            for a in product((0, 1), repeat=len(inc)):
                port = (i, v, a)
                labels = [(i, e, cell) for e, cell in zip(inc, a)]
                if v == 0:
                    labels.append((i, "unit"))
                path = [vertex("path") for _ in labels]
                owners[path[0]] = port
                for j, u in enumerate(path):
                    groups[labels[j]].append(u)
                paths[port] = path, [edge(u, w) for u, w in zip(path, path[1:])], labels
    for label, items in groups.items():
        root = tree(items, label)
        if label[-1] == "unit":
            roots.append(root)
    top = tree(roots, "top")
    if mode == "AND":
        for v in roots:
            role[v] = "odd"
    else:
        role[top] = "odd"
    W = sum(len(p) for p, _, _ in paths.values())
    assert len(edges) + len(adj) <= 13*W and max(map(len, adj.values())) <= 3
    assert len(set(frozenset(e) for e in edges)) == len(edges)
    assert all(u != v for u, v in edges)
    counts.update(vertices=len(adj), edges=len(edges), incidences=W)

    def enabled(v, ones, words):
        if role[v] == "path":
            return not ones or (len(ones) == len(adj[v]) and
                                (v not in owners or owners[v] in words))
        if mode == "AND" and ((role[v] == "top" and ones) or ones & top_links):
            return False
        return len(ones) % 2 == int(role[v] == "odd")

    indices = set(range(len(blocks)))
    each = [{i} for i in indices]
    for active in (each if mode == "OR" else [indices]):
        for x in product(*(range(1 << m) if i in active else [0]
                           for i, m in source_edges.items())):
            words = {(i, v, tuple(bit(x[i], e) for e in inc))
                     for (i, v), inc in incident.items() if i in active}
            chosen = {}
            for port, (path, _, _) in paths.items():
                for u in path:
                    for e in adj[u]:
                        chosen[e] = int(port in words)
            if mode == "AND":
                for e in top_links:
                    chosen[e] = 0
            for u in order:
                unknown = set(adj[u]) - chosen.keys()
                assert len(unknown) <= 1
                if unknown:
                    chosen[unknown.pop()] = (int(role[u] == "odd") +
                                              sum(chosen.get(e, 0) for e in adj[u])) % 2
            assert len(chosen) == len(edges)
            for v in adj:
                assert enabled(v, {e for e in adj[v] if chosen[e]}, words)
            counts["row tests"] += 1

    # A fixed odd charge spread across three vertices of the *same* graph.
    actual = {0, 1, 2}
    for tested in ([indices] if mode == "OR" else each):
        anchor = top if mode == "OR" else roots[next(iter(tested))]
        parent = {anchor: None}
        bfs = [anchor]
        for u in bfs:
            for e in adj[u]:
                a, b = edges[e]
                v = a ^ b ^ u
                if v not in parent:
                    parent[v] = e
                    bfs.append(v)
        assert len(bfs) == len(adj)
        mask = [0]*len(edges)
        for v in bfs[:0:-1]:
            mask[parent[v]] = (int(v in actual) + sum(mask[e] for e in adj[v])) % 2
        assert all((sum(mask[e] for e in adj[v]) + (v == anchor)) % 2 == (v in actual)
                   for v in adj)
        for y in product(*(range(1 << (2*m)) if i in tested else [0]
                           for i, m in source_edges.items())):
            def value(label):
                if label == "top":
                    return int(mode == "OR")
                if label[0] not in tested:
                    return 0
                if len(label) == 2:
                    return 1
                i, e, cell = label
                return bit(y[i], 2*e + cell)

            slope = {e: value(c) for e, c in colors.items()}
            words = set()
            for port, (_, internal, labels) in paths.items():
                i, v, a = port
                if i not in tested or sum(bit(y[i], 2*e + c)
                                          for e, c in zip(incident[i, v], a)) % 2 == (v == 0):
                    words.add(port)
                for j, e in enumerate(internal):
                    slope[e] = sum(map(value, labels[j+1:])) % 2
            assert len(slope) == len(edges)
            for v, star in adj.items():
                for a in product((0, 1), repeat=len(star)):
                    if enabled(v, {e for e, t in zip(star, a) if t}, words):
                        counts["covered tuples"] += 1
                        assert sum(mask[e] ^ (slope[e] & t)
                                   for e, t in zip(star, a)) % 2 == (v in actual)
            counts["column tests"] += 1
    print(mode, dict(counts))


if __name__ == "__main__":
    for case in ([(2, [(0, 1)]), (3, [(0, 1), (1, 2)])],
                 [(1, []), (5, [(0, j) for j in range(1, 5)])],
                 [(3, [(0, 1), (1, 2), (0, 2)])]):
        for kind in ("OR", "AND"):
            layout(case, kind)
