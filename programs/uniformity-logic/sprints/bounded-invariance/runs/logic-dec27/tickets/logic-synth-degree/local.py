"""Compare marked two-variable types before and after induced restriction."""
from itertools import combinations
from random import Random


def graph(n, pairs):
    g = {x: set() for x in range(n)}
    for x, y in pairs:
        assert x != y
        g[x].add(y)
        g[y].add(x)
    return g


def balls(g, roots, radius):
    found = set(roots)
    outer = found.copy()
    for _ in range(radius):
        outer = {y for x in outer for y in g[x]} - found
        found.update(outer)
    return found


def restrict(g, vs):
    return {x: g[x] & vs for x in vs}


def reduce_marked(g, marks, q, d):
    inner = balls(g, marks, q)
    keep = balls(g, marks, q+1)
    keep.update(sorted(x for x in g.keys() - marks if not g[x])[:2])
    outside = sorted(x for x in g.keys() - inner if g[x])
    if len(outside) < d+2:
        keep.update(outside)
    else:
        for x in outside[:d+2]:
            keep.update((x, min(g[x])))
    return restrict(g, keep)


def signatures(g, h, marks, q):
    # A retained point can see itself, an adjacent point or a different nonneighbor.
    # Refine together so that tokens can be compared across the two structures.
    colors = [{x: x if x in marks else -1 for x in a} for a in (g, h)]
    for _ in range(q):
        next_round = []
        ids = {}
        for a, c in zip((g, h), colors):
            def key(x):
                return (c[x], frozenset(c[y] for y in a[x]),
                        frozenset(c[y] for y in a.keys() - a[x] - {x}))
            next_round.append({x: ids.setdefault(key(x), len(ids)) for x in a})
        colors = next_round
    return colors


def test(g, marks, q, d):
    h = reduce_marked(g, marks, q, d)
    assert marks <= h.keys() <= g.keys()
    assert all(h[x] == g[x] & h.keys() and bool(h[x]) == bool(g[x]) for x in h)
    assert max(map(len, h.values())) <= d
    b = sum(d**j for j in range(q+2))
    assert len(h) <= len(marks)*b + 2*(d+2)+2
    if len(h) == len(g):
        return 0
    left, right = signatures(g, h, marks, q)
    assert all(left[x] == right[x] for x in marks)
    assert set(left.values()) == set(right.values())
    return len(g) - len(h)


def adverse():
    # Keeping one endpoint per outside edge creates isolates.
    g = graph(12, [(0, 1)] + [(i, i+5) for i in range(2, 7)])
    broken = restrict(g, {0, 1, 2, 3, 4})
    repaired = reduce_marked(g, {0}, 3, 1)
    assert all(g.values()) and not all(broken.values()) and all(repaired.values())
    a, b = signatures(g, broken, {0}, 3)
    assert a[0] != b[0] and test(g, {0}, 3, 1) == 4

    # With only d+1 outside positives they may exhaust a closed neighborhood.
    for d in range(1, 6):
        clique = list(combinations(range(1, d+2), 2))
        g = graph(d+4, clique + [(d+2, d+3)])
        broken = restrict(g, set(range(d+2)))
        a, b = signatures(g, broken, {0}, 3)
        assert a[0] != b[0]
        assert balls(g, {0}, 4) == balls(broken, {0}, 4) == {0}
        test(g, {0}, 3, d)

    # An isolated root and one versus two other isolates are distinguishable.
    g = graph(15, [(i, i+1) for i in range(3, 15, 2)])
    a, b = signatures(g, restrict(g, g.keys() - {2}), {0}, 3)
    assert a[0] != b[0]

    # Copying a leaf to the same center breaks a degree cap of two.
    assert max(map(len, graph(3, [(0, 1), (0, 2)]).values())) == 2
    assert max(map(len, graph(4, [(0, 1), (0, 2), (0, 3)]).values())) == 3
    print("caught lost nonedges, new isolates, rare isolates and degree overflow")


def controls():
    total = cuts = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for m in range(1 << len(pairs)):
            g = graph(n, (p for j, p in enumerate(pairs) if m >> j & 1))
            d = max(map(len, g.values()))
            for mask in range(1, 1 << n):
                marks = {x for x in range(n) if mask >> x & 1}
                for q in range(4):
                    total += 1
                    cuts += bool(test(g, marks, q, d))
    print(total, "graph, flag-set and depth cases through five points,", cuts, "strict cuts")

    rng = Random(417)
    cuts = removed = 0
    for case in range(224):
        n = rng.randint(36, 96)
        d = rng.randint(1, 5)
        q = rng.randint(0, 5)
        g = graph(n, [])
        for _ in range(2*n):
            x, y = rng.sample(range(n), 2)
            if max(len(g[x]), len(g[y])) < d:
                g[x].add(y)
                g[y].add(x)
        marks = set(rng.sample(range(n), rng.randint(1, 8)))
        diff = test(g, marks, q, d)
        removed += diff
        cuts += bool(diff)
    print("224 seeded graphs,", cuts, "strict cuts,", removed, "omitted points")
    # Overlap, disjoint balls and distant comparable path endpoints.
    path = graph(125, [(x, x+1) for x in range(124)])
    for q in range(7):
        assert test(path, {5, 6, 91, 112}, q, 2) > 0
    print("seven overlapping-ball controls on a 125-point path")
    adverse()


if __name__ == "__main__":
    controls()
