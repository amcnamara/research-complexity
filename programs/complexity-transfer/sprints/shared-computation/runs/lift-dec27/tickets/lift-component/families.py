"""Two spanning residuals on the same WIDTH host at the same cycle rank."""
from collections import defaultdict
from itertools import product


def edge(a, b):
    assert a != b
    return (min(a, b), max(a, b))


def spanning_edges(adj, starts):
    todo = list(starts)
    seen = set(todo)
    for u in todo:
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
                yield u, v
    assert len(seen) == len(adj)


def check(q, k):
    assert 3 <= k <= q//25
    cells = range(q*q)
    n = 8*q*q

    def at(x, y):
        return (x % q)*q + y % q

    base = [[] for _ in cells]
    host = [[] for _ in range(n)]
    representative = {}

    def put(u, v):
        assert u != v and v not in host[u]
        host[u].append(v)
        host[v].append(u)

    for a in cells:
        x, y = divmod(a, q)
        for j in range(8):
            put(8*a+j, 8*a+(j+1) % 8)
        ends = [at(x+2*y+j, y) for j in (0, 1)] + [at(x, y+2*x+j) for j in (0, 1)]
        for j, b in enumerate(ends):
            u, v = 8*a+j, 8*b+4+j
            put(u, v)
            if a != b:
                base[a].append(b)
                base[b].append(a)
                representative[edge(a, b)] = edge(u, v)
    assert all(len(a) == 3 for a in host)
    rank = (k-1)**2
    cactus = {representative[edge(u, v)] for u, v in spanning_edges(base, [0])}
    for a in cells:
        for j in range(8 if a < rank else 7):
            cactus.add(edge(8*a+j, 8*a+(j+1) % 8))

    # The first k pairs of columns in a band starting at ceil(q/5).
    lo = (q+4)//5
    assert lo + 2*k-1 <= 3*q//10
    attachments = defaultdict(set)
    bridges = set()
    wall = set()
    grid = set()

    def join(i, j, dx, dy):
        x, y = lo+i, lo+j
        a, b = at(x, y), at(x+dx, y+dy)
        mid = at(x-2*y*dx, y-2*x*dy)
        assert mid not in bridges
        bridges.add(mid)
        s = 2*dy
        attachments[a].add(s+4)
        attachments[b].add(s+5)
        wall.add(edge(8*a+s+4, 8*mid+s))
        wall.add(edge(8*mid+s, 8*mid+s+1))
        wall.add(edge(8*mid+s+1, 8*b+s+5))
        u, v = (i//2, j), ((i+dx)//2, j+dy)
        if u != v:
            assert edge(u, v) not in grid
            grid.add(edge(u, v))

    for i, j in product(range(2*k), range(k)):
        if i+1 < 2*k:
            join(i, j, 1, 0)
        if j+1 < k and (i+j) % 2 == 0:
            join(i, j, 0, 1)
    assert len(attachments) == 2*k*k and bridges.isdisjoint(attachments)
    assert all(1 <= len(p) <= 3 for p in attachments.values())
    assert grid == {edge((a, b), (a+dx, b+dy))
                    for a, b in product(range(k), repeat=2)
                    for dx, dy in ((1, 0), (0, 1)) if a+dx < k and b+dy < k}
    for a, ports in attachments.items():
        for j in range(min(ports), max(ports)):
            wall.add(edge(8*a+j, 8*a+j+1))
    core = {u for e in wall for u in e}
    assert len(wall)-len(core)+1 == rank
    wall.update(edge(u, v) for u, v in spanning_edges(host, sorted(core)))
    for kept in (cactus, wall):
        assert len(kept) == n-1+rank
        graph = [[] for _ in range(n)]
        for u, v in kept:
            assert v in host[u]
            graph[u].append(v)
            graph[v].append(u)
        assert sum(1 for _ in spanning_edges(graph, [0])) == n-1
    print("q,k", q, k, "spanning vertices", n, "edges each", len(wall), "cycle rank", rank)


if __name__ == "__main__":
    for q, k in [(75, 3), (101, 4), (127, 5), (151, 6)]:
        check(q, k)
