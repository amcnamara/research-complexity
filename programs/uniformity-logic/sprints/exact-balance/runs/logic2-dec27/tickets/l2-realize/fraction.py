"""Check bad-edge switching on labelled ports, including loops and double edges."""
from collections import Counter
from itertools import permutations


def adj(edges):
    g = [[] for _ in range(1 + max(max(pair) for pair in edges))]
    for i, (x, y) in enumerate(edges):
        g[x].append((y, i))
        g[y].append((x, i))
    assert max(map(len, g)) <= 3
    return g


def near(g, x, radius, omit=None):
    nodes = {x}
    for _ in range(radius):
        nodes |= {v for u in nodes for v, i in g[u] if i != omit}
    return nodes


def check(left, right, background, cutoff):
    m = len(left)

    def current(perm):
        edges = [(x, right[j]) for x, j in zip(left, perm)]
        g = adj(edges + background)
        bad = {i for i, (x, y) in enumerate(edges) if y in near(g, x, cutoff-1, i)}
        return edges, g, bad

    counts = Counter()
    incoming = Counter()
    for p in permutations(range(m)):
        edges, g, bad = current(p)
        counts[len(bad)] += 1
        for i in bad:
            x, y = edges[i]
            avoid = near(g, x, cutoff) | near(g, y, cutoff)
            for j, (_, v) in enumerate(edges):
                if j in bad or v in avoid:
                    continue
                r = list(p)
                r[i], r[j] = r[j], r[i]
                _, new, defects = current(r)
                assert defects <= bad - {i}
                assert y in near(new, x, cutoff-1)
                # Recover the source from the target, left stub i and right stub p[i].
                k = r.index(p[i])
                incoming[tuple(r)] += 1
                r[i], r[k] = r[k], r[i]
                assert tuple(r) == p
    for p, arrows in incoming.items():
        _, g, _ = current(p)
        assert arrows <= sum(y in near(g, x, cutoff-1) for x in left for y in right)
    print("Pairs, allowed, all, arrows", m, counts[0], counts.total(), incoming.total())
    return counts[0]


def perfect(points):
    if not points:
        yield []
        return
    for i in range(1, len(points)):
        for rest in perfect(points[1:i] + points[i+1:]):
            yield [(points[0], points[i]), *rest]


def uncolored(n):
    # Two labelled stubs per vertex. Loops, doubles and triangles are forbidden.
    ok, total = 0, 0
    for edges in perfect([i for i in range(n) for _ in range(2)]):
        g = adj(edges)
        total += 1
        ok += all(y not in near(g, x, 2, i) for i, (x, y) in enumerate(edges))
    print("Rare class vertices, allowed, all", n, ok, total)
    return ok, total


if __name__ == "__main__":
    pts = list(range(7))
    assert check(pts, pts, [], 3) == 720  # Exactly one seven-cycle.
    check(pts, pts, [(0, 1), (2, 3), (4, 5)], 3)
    check([0, 0, 1, 1, 2, 2], [3, 3, 4, 4, 5, 5], [(0, 3)], 3)
    check(list(range(6)), list(range(6, 12)),
          [(0, 1), (1, 2), (2, 0), (6, 7), (7, 8), (8, 6), (3, 9)], 4)
    assert uncolored(3) == (0, 15)
    assert uncolored(4) == (48, 105)
    assert uncolored(5) == (384, 945)
