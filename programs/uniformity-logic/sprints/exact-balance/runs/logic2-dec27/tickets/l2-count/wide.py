"""Check short cycles, private vertices and layer sizes of the heptagon example."""
from collections import Counter, defaultdict, deque


def network(k):
    # Split a grid point into horizontal and vertical vertices and subdivide
    # every resulting edge once.
    adj = [[] for _ in range(2*k*k)]

    def connect(u, v):
        w = len(adj)
        adj.append([u, v])
        adj[u].append(w)
        adj[v].append(w)

    for i in range(k):
        for j in range(k):
            u = 2*(i*k+j)
            connect(u, u+1)
            if j:
                connect(u, u-2)
            if i:
                connect(u+1, u+1-2*k)
    return adj


def glue(k):
    base = network(k)
    vertices = [[(v, i) for i in range(7)] for v in range(len(base))]
    for v, neighbors in enumerate(base):
        assert len(neighbors) <= 3
        for i, u in enumerate(neighbors):
            if v < u:
                j = base[u].index(v)
                for r in (0, 1):
                    vertices[u][2*j+r] = vertices[v][2*i+r]
    adj = defaultdict(set)
    for face in vertices:
        assert len(set(face)) == 7
        for a, b in zip(face, face[1:]+face[:1]):
            adj[a].add(b)
            adj[b].add(a)
    return adj, vertices


def short(adj):
    def visit(path):
        v = path[-1]
        if len(path) >= 3 and path[0] in adj[v] and path[1] < v:
            yield frozenset(path)
        if len(path) < 7:
            for u in adj[v]:
                if u > path[0] and u not in path:
                    yield from visit(path+(u,))
    for start in adj:
        yield from visit((start,))


def layers(adj, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for u in adj[v]:
            if u not in dist:
                dist[u] = dist[v]+1
                queue.append(u)
    assert len(dist) == len(adj)
    return max(Counter(dist.values()).values())


def check(k):
    adj, faces = glue(k)
    assert max(map(len, adj.values())) == 3
    cycles = list(short(adj))
    assert Counter(cycles) == Counter(map(frozenset, faces))
    multiplicities = Counter(x for cycle in cycles for x in cycle)
    assert all(any(multiplicities[v] == 1 for v in c) for c in cycles)
    # With as many isolates as active vertices, losing ANY one edge
    # loses the middle. Check all single deletions by walk propagation
    # on the smallest examples independently of the cycle lists.
    if k <= 3:
        lost = 0
        for a in adj:
            for b in adj[a]:
                if a >= b:
                    continue
                root = next(f[6] for f in faces if a in f and b in f)
                reach = {root}
                for _ in range(7):
                    reach = {u for v in reach for u in adj[v] if {u, v} != {a, b}}
                assert root not in reach
                lost += 1
        assert 2*lost == sum(map(len, adj.values()))
    peak = layers(adj, faces[k*k][6])
    print("side", k, "vertices before padding", len(adj), "cycles", len(cycles),
          "sample peak layer", peak)
    return peak


if __name__ == "__main__":
    for k in [2, 3, 5, 10]:
        check(k)
    assert check(20) > 40
