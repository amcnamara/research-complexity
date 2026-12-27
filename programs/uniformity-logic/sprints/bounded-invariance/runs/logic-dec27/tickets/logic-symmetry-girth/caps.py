"""One-edge attachments for cubic graphs with a girth promise.

Vertices are numbered from zero. A cap lacks one edge at its root 0.
No root or other coordinates are supplied to the pointed reader.
"""
from collections import deque
from itertools import combinations


def edge(g, a, b):
    assert a != b and b not in g[a]
    g[a].add(b)
    g[b].add(a)


def distances(g, s, limit=None, omit=None):
    d = {s: 0}
    todo = deque([s])
    while todo:
        x = todo.popleft()
        if limit is not None and d[x] >= limit:
            continue
        for y in g[x]:
            if y not in d and (x, y) != omit:
                d[y] = 1+d[x]
                todo.append(y)
    return d


def long_cycles(g, girth):
    # Every cycle uses an edge and an alternative path between its ends.
    return all(y not in distances(g, x, girth-2, (x, y))
               for x, row in enumerate(g) for y in row if x < y)


def is_cap(g, girth, height):
    d = distances(g, 0)
    return (len(d) == len(g) and max(d.values()) <= height
            and all(len(row) == 3-(x == 0) and x not in row
                    and all(x in g[y] for y in row) for x, row in enumerate(g))
            and long_cycles(g, girth))


def full(girth, h, audit=False):
    # The existence proof guarantees the choices at h >= girth+2.
    # Smaller values can be tried on individual fixtures.
    assert girth >= 3 and h >= 2
    n = 2**h
    g = [set() for _ in range(2*n-1)]
    for i in range(1, len(g)):
        edge(g, (i-1)//2, i)
    leaves = range(n-1, 2*n-1)
    left = set(leaves)
    direct = switches = repeated = 0
    while left:
        x = min(left)
        near = distances(g, x, girth-2)
        choices = left-near.keys()
        if choices:
            y = min(choices)
            edge(g, x, y)
            direct += 1
        else:
            y = x if len(g[x]) == 1 else min(left-{x})
            block = distances(g, x, girth-1).keys() | distances(g, y, girth-1).keys()
            u = next((a for a in leaves if a not in block), None)
            if u is None:
                raise ValueError("no distant leaf for this smaller height")
            assert len(g[u]) == 3
            v = min(a for a in g[u] if a in leaves)
            g[u].remove(v)
            g[v].remove(u)
            edge(g, x, u)
            edge(g, y, v)
            switches += 1
            repeated += x == y
        for a in {x, y}:
            if len(g[a]) == 3:
                left.remove(a)
        if audit:
            assert long_cycles(g, girth)
    assert direct+switches == n
    assert is_cap(g, girth, h) and max(distances(g, 0).values()) == h
    return g, (direct, switches, repeated)


def root_graph(n, edges):
    g = [set() for _ in range(n)]
    for a, b in edges:
        edge(g, a, b)
    return g


def minimum_small(girth, h, top=11):
    """Enumerate rooted near-cubic graphs, fixing the two root neighbors.

    'top' is a test limit only. The proof uses the full finite bound.
    """
    def extend(x):
        if x == n:
            if is_cap(g, girth, h):
                return g
            return None
        need = 3-len(g[x])
        candidates = [y for y in range(x+1, n) if len(g[y]) < 3]
        for ys in combinations(candidates, need):
            valid = True
            for y in ys:
                if y in distances(g, x, girth-2):
                    valid = False
                edge(g, x, y)
            if valid:
                result = extend(x+1)
                if result:
                    return result
            for y in ys:
                g[x].remove(y)
                g[y].remove(x)
        return None

    for n in range(5, min(2**(h+1)-1, top)+1, 2):
        g = root_graph(n, [(0, 1), (0, 2)])
        if extend(1):
            return g
    raise ValueError("increase test limit")


def small_full(girth, h):
    """Join leaves in bit-reversed order for a small test example."""
    n = 2**h
    seq = [n-1+int(format(i, f"0{h}b")[::-1], 2) for i in range(n)]
    g = root_graph(2*n-1, [(i, (i-1)//2) for i in range(1, 2*n-1)])
    for x, y in zip(seq, seq[1:]+seq[:1]):
        edge(g, x, y)
    assert is_cap(g, girth, h) and max(distances(g, 0).values()) == h
    return g


def cases():
    for girth in range(3, 11):
        for h in (girth+2, girth+3):
            g, events = full(girth, h, audit=(girth <= 5))
            print("girth bound", girth, "height", h, "vertices", len(g),
                  "direct, switched, repeated", events)
    for girth, h in ((3, 3), (4, 3), (5, 4)):
        short = minimum_small(girth, h-1)
        big = small_full(girth, h)
        print("small fixtures", girth, "short", len(short), "long", len(big))


if __name__ == "__main__":
    cases()
