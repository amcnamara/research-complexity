"""Finite controls for the deletion messages and the two kinds of switch.

Only Python's standard library is needed.  Ball vertices are numbered from
zero, with the root first.  Input graphs are lists of adjacency sets.
"""

from itertools import combinations, permutations, product


class Graph(list):
    """Adjacency lists with persistent vertex colours for the trimmed tests."""

    def __init__(self, n):
        super().__init__(set() for _ in range(n))
        self.labels = [0] * n


def graph(n, edges=()):
    result = Graph(n)
    for a, b in edges:
        assert a != b and b not in result[a]
        result[a].add(b)
        result[b].add(a)
    return result


def edges(G):
    return [(a, b) for a, row in enumerate(G) for b in row if a < b]


def within(G, v, r, omit=None):
    distances = {v: 0}
    queue = [v]
    for a in queue:
        if distances[a] == r:
            continue
        for b in G[a]:
            if b not in distances and (min(a, b), max(a, b)) != omit:
                distances[b] = distances[a] + 1
                queue.append(b)
    return distances


def ball(G, v, r, omit=None, trim=False):
    d = within(G, v, r, omit)
    ids = {a: i for i, a in enumerate(d)}
    result = graph(len(ids), ((ids[a], ids[b]) for a in d for b in G[a]
                              if a < b and b in d and (a, b) != omit
                              and not (trim and d[a] == d[b] == r)))
    result.labels = [G.labels[a] for a in d]
    return result


def key(B):
    """Exact rooted isomorphism test by permutations within distance layers."""
    depths = within(B, 0, len(B))
    assert len(depths) == len(B)
    layers = [[v for v in depths if depths[v] == i]
              for i in range(1 + max(depths.values()))]
    E = edges(B)
    best = None
    for parts in product(*(permutations(layer) for layer in layers)):
        order = {v: j for j, v in enumerate(u for p in parts for u in p)}
        code = (tuple(B.labels[v] for v in order),
                tuple(sorted((min(order[a], order[b]), max(order[a], order[b]))
                             for a, b in E)))
        if best is None or code < best:
            best = code
    return len(B), tuple(best)


def read(H, ports, v, r, skip=None, trim=False):
    """Construct from the base and incoming labels only, ignoring the matching."""
    seen = within(H, v, r)
    result = ball(H, v, r, trim=trim)
    for i, (w, depth) in enumerate(seen.items()):
        if depth == r:
            continue
        for name, incoming in ports[w]:
            if (w, name) == skip:
                continue
            piece = ball(incoming, 0, r - depth - 1, trim=trim)
            j = len(result)
            result.extend({j + z for z in row} for row in piece)
            result.labels.extend(piece.labels)
            result[i].add(j)
            result[j].add(i)
    return result


def compare(G, H, added, r, trim=False):
    """Compare every predicted ball and message with direct deletion in G."""
    ports = [[] for _ in H]
    checks = []
    for k, (u, v) in enumerate(added):
        edge = (min(u, v), max(u, v))
        assert v not in H[u] and v in G[u]
        assert v not in within(G, u, 2*r - int(trim), edge)
        for a, b in ((u, v), (v, u)):
            ports[a].append((k, ball(G, b, r-1, edge, trim)))
            checks.append((a, k, key(ball(G, a, r-1, edge, trim))))
    for v, k, label in checks:
        assert key(read(H, ports, v, r-1, (v, k), trim)) == label
    for v in range(len(H)):
        assert key(read(H, ports, v, r, trim=trim)) == key(ball(G, v, r, trim=trim))
    return len(G), len(checks)


def small(trim):
    graphs = roots = messages = 0
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            G = graph(n, (e for i, e in enumerate(pairs) if mask >> i & 1))
            if max(map(len, G)) > 3:
                continue
            graphs += 1
            for r in (1, 2):
                keep, added = [], []
                for a, b in edges(G):
                    short = b in within(G, a, 2*r - int(trim), (a, b))
                    (keep if short else added).append((a, b))
                H = graph(n, keep)
                if trim:
                    G.labels = H.labels = list(map(len, G))
                u, v = compare(G, H, added, r, trim)
                roots += u
                messages += v
    assert graphs == 12911
    print(f"{trim=}, {graphs} graphs, {roots} rooted balls, {messages} outgoing labels")


def forced_switch(asymmetric):
    # m is strictly above the threshold in the note. One unit is left
    # unfinished after pairing all others into a directed ring.
    r = 2
    g = 2*r + 1
    m = 6 * (3 * 2**(g-1) - 2) + 1
    if asymmetric:
        # Triangles with a pendant edge. At depth one, a triangle and
        # a single edge distinguish the two sides of the connector.
        base = [(i+u, i+v) for i in range(0, 4*m, 4)
                for u, v in ((0, 1), (1, 2), (2, 0), (1, 3))]
        H = graph(4*m, base)
        left, right = list(range(0, 4*m, 4)), list(range(3, 4*m, 4))
    else:
        H = graph(m)
        left = right = list(range(m))
    added = [(left[i], right[(i + 1) % (m-1)]) for i in range(m-1)]
    G = graph(len(H), edges(H) + added)
    a, b = left[-1], right[-1]
    assert b in within(G, a, g-1)  # the only free pair is forbidden
    x, y = added.pop()
    U = set(within(G, a, g-1)) | set(within(G, b, g-1))
    assert x not in U and y not in U
    added.extend([(x, b), (a, y)])
    G = graph(len(H), edges(H) + added)
    assert max(map(len, G)) <= 3
    left_types = {key(ball(G, u, r-1, tuple(sorted((u, v))))) for u, v in added}
    right_types = {key(ball(G, v, r-1, tuple(sorted((u, v))))) for u, v in added}
    assert len(left_types) == len(right_types) == 1
    assert (left_types != right_types) == asymmetric
    roots, messages = compare(G, H, added, r)
    print(f"asymmetric={asymmetric}, {roots} rooted balls, {messages} outgoing labels")


def controls():
    # A diamond contains two triangles sharing an edge. Join its tips by
    # a long path. The two tips are in the same base component.
    H = graph(12, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)])
    added = [(0, 4)] + [(u, u+1) for u in range(4, 11)] + [(11, 3)]
    G = graph(len(H), edges(H) + added)
    print("diamond at radius three", compare(G, H, added, 3))
    # With three degree-two vertices, the cover trees do not certify
    # triangle-free realization, even with arbitrarily many isolates.
    triangle = graph(3, [(0, 1), (1, 2), (2, 0)])
    isolated = graph(3)
    pretend = [[(0, graph(1)), (1, graph(1))] for _ in isolated]
    assert all(key(read(isolated, pretend, v, 1)) != key(ball(triangle, v, 1))
               for v in range(3))
    print("three-vertex short-cycle control distinguished")


if __name__ == "__main__":
    small(False)
    small(True)
    controls()
    forced_switch(False)
    forced_switch(True)
