"""Finite checks of the short-cycle decomposition and the common-port switch."""
from collections import Counter
from itertools import combinations, permutations


def edge(adj, x, y):
    assert x != y and y not in adj[x] and max(len(adj[x]), len(adj[y])) < 3
    adj[x].add(y)
    adj[y].add(x)


def drop(adj, x, y):
    adj[x].remove(y)
    adj[y].remove(x)


def distances(adj, x, r, omit=None):
    depth = {x: 0}
    todo = [x]
    for u in todo:
        if depth[u] < r:
            for v in adj[u]:
                if v not in depth and (u, v) != omit and (v, u) != omit:
                    depth[v] = depth[u] + 1
                    todo.append(v)
    return depth


def ball(adj, x, r, omit=None):
    vertices = distances(adj, x, r, omit).keys()
    return {u: {v for v in adj[u] & vertices if (u, v) != omit and (v, u) != omit}
            for u in vertices}


def skeleton(adj, r):
    kept = [set() for _ in adj]
    for u, neighbors in enumerate(adj):
        for v in neighbors:
            if u < v and v in distances(adj, u, 2*r, (u, v)):
                edge(kept, u, v)
    return kept


def compare(adj, kept, x, r, skip=None):
    # Use original names to detect collisions before forgetting the labels.
    made = ball(kept, x, r)
    for u, length in distances(kept, x, r).items():
        if length == r:
            continue
        for v in adj[u] - kept[u]:
            if (u, v) == skip:
                continue
            part = ball(adj, v, r-length-1, (u, v))
            assert made.keys().isdisjoint(part)
            made.update(part)
            made[u].add(v)
            made[v].add(u)
    assert made == ball(adj, x, r, skip)


def examine(adj, r):
    kept = skeleton(adj, r)
    sides = 0
    for x in range(len(adj)):
        compare(adj, kept, x, r)
        for y in adj[x] - kept[x]:
            compare(adj, kept, x, r-1, (x, y))
            sides += 1
    return len(adj), sides


def small(n):
    adj = [set() for _ in range(n)]
    edges = list(combinations(range(n), 2))
    stats = Counter()

    def visit(i):
        if i == len(edges):
            for r in (1, 2):
                whole, sides = examine(adj, r)
                stats.update(graphs=1, whole=whole, sides=sides)
            return
        visit(i+1)
        a, b = edges[i]
        if max(len(adj[a]), len(adj[b])) < 3:
            edge(adj, a, b)
            visit(i+1)
            drop(adj, a, b)

    visit(0)
    return stats


def polygon(adj, n):
    start = len(adj)
    adj.extend(set() for _ in range(n))
    for i in range(n):
        edge(adj, start+i, start+(i+1) % n)
    return start


def match(adj, left, right, g):
    """Complete one type. Make direct far pairs, then use a far donor."""
    assert len(left) == len(right) > 6*(3*2**g - 2)
    pending = list(reversed(right))
    pairs = []
    switches = 0
    for x in left:
        close = distances(adj, x, g-1)
        i = next((i for i in reversed(range(len(pending))) if pending[i] not in close), None)
        if i is not None:
            y = pending.pop(i)
            edge(adj, x, y)
            pairs.append((x, y))
            continue
        y = pending.pop()
        # Every remaining right port is close to x. A far right port
        # is therefore already matched, even with many pending ports.
        avoid = distances(adj, x, g).keys() | distances(adj, y, g).keys()
        j = next(j for j, (_, v) in enumerate(pairs) if v not in avoid)
        u, v = pairs.pop(j)
        drop(adj, u, v)
        edge(adj, x, v)
        edge(adj, u, y)
        pairs.extend([(x, v), (u, y)])
        switches += 1
    assert Counter(left) == Counter(x for x, _ in pairs)
    assert Counter(right) == Counter(y for _, y in pairs)
    return pairs, switches


def canonical(piece, root):
    # Used only at radius two on the explicit fixtures.
    near = piece[root]
    far = piece.keys() - near - {root}
    def word(v):
        return tuple(b in piece[a] for a, b in combinations(v, 2))
    return len(near), len(far), min(word((root,) + a + b)
                                  for a in permutations(near) for b in permutations(far))


def predict(adj, root, ports):
    # Allocate fresh copies of the given one-step messages at open ports.
    piece = ball(adj, root, 2)
    fresh = len(adj)
    for u, depth in distances(adj, root, 1).items():
        if u in ports:
            v = fresh
            fresh += 1
            piece[v] = {u}
            piece[u].add(v)
            if depth == 0:
                a, b = fresh, fresh+1
                fresh += 2
                piece[v].update([a, b])
                piece[a], piece[b] = {v}, {v}
                if ports[u] == 3:
                    piece[a].add(b)
                    piece[b].add(a)
    return canonical(piece, root)


def completion(mixed):
    # A one-step side is a triangle (3) or a path on three vertices (4).
    # In each fixture both direct pairing and a forced final switch occur.
    adj, left, right = [], [], []
    m = 6*(3*2**5-2) + 1
    for _ in range(m):
        x = polygon(adj, 3)
        left.append(x)
        right.append(polygon(adj, 4) if mixed else x+1)
    if mixed:
        # The only kept edge outside the short-cycle subgraph.
        edge(adj, left[-1]+1, right[-1]+1)
    else:
        right = right[1:-1] + right[:1] + right[-1:]
    ports = {x: 4 if mixed else 3 for x in left}
    ports.update({y: 3 for y in right})
    expected = [predict(adj, v, ports) for v in range(len(adj))]
    fixed = skeleton(adj, 2)
    pairs, switches = match(adj, left, right, 5)
    assert switches == 1 and skeleton(adj, 2) == fixed
    for x, y in pairs:
        for a, b in [(x, y), (y, x)]:
            view = ball(adj, b, 1, (a, b))
            assert len(view) == 3 and len(view[b]) == 2
            assert sum(map(len, view.values())) == (6 if ports[a] == 3 else 4)
    assert expected == [canonical(ball(adj, v, 2), v) for v in range(len(adj))]
    return len(adj), len(pairs), switches


if __name__ == "__main__":
    for r in range(1, 6):
        for n in (2*r+1, 2*r+2):
            adj = []
            polygon(adj, n)
            assert sum(map(len, skeleton(adj, r))) == (2*n if n == 2*r+1 else 0)
            examine(adj, r)
    print("Vertices, pairs, switches", completion(False), completion(True))
    print("Graph-radius cases", sum((small(n) for n in range(1, 7)), Counter()))
