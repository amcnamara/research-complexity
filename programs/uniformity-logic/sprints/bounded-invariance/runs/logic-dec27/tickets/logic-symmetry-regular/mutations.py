"""Degree-preserving changes around a marker, on simple cubic graphs."""
from itertools import combinations
from cubic import all_starts, make, need, cost


def edit(g, cut, add):
    for a, b in cut:
        g[a].remove(b)
        g[b].remove(a)
    for a, b in add:
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)


def switches():
    # Window = marker with its cap, plus a diamond on either side.
    k = 10
    g, (c,) = make([0], [0], [0], 1)
    cap = c.caps[8]
    before, after = c.arms[8][7:9]
    window = set(cap+before+after)
    edges = sorted((x, y) for x in window for y in g[x] & window if x < y)
    intact = altered = 0
    for (a, b), (u, v) in combinations(edges, 2):
        if len({a, b, u, v}) != 4:
            continue
        cut = [(a, b), (u, v)]
        for i, j in ((u, v), (v, u)):
            if i in g[a] or j in g[b]:
                continue
            add = [(a, i), (b, j)]
            edit(g, cut, add)
            hits = all_starts(g, 1)
            if hits:
                assert hits == {x: c.root for x in c.votes}
                intact += 1
            else:
                altered += 1
            edit(g, add, cut)
    print("local switches in window", len(window), "with", len(edges), "internal edges",
          "still balanced", intact, "rejected", altered, "starts", (intact+altered)*len(g))
    assert altered and intact and len(g) == cost(k-9)


def shifts():
    g, (c,) = make([0], [0], [0], 2)
    m = c.caps[8][0]
    u = c.arms[8][7][-1]
    v, _, _, w = c.arms[8][8]
    z = c.arms[8][9][0]
    # Move the same marker over an intact diamond by rotating three edges.
    edit(g, [(u, m), (m, v), (w, z)], [(u, v), (w, m), (m, z)])
    for expected in (0, 1):
        def same(a, *rest):
            need(a == expected and set(rest) == {a})
        hits = all_starts(g, 2, same)
        assert hits == ({x: c.root for x in c.votes} if expected else {})
    print("one legal marker shift changes decoded label, starts", 2*len(g))


def defects():
    g, (c,) = make([0], [0], [0], 1)
    a, b, u, v = (c.tips[i] for i in (3, 4, 6, 7))
    edit(g, [(a, b), (u, v)], [(a, v), (b, u)])
    assert not all_starts(g, 1)

    g, (c, d) = make([0, 0], [0, 1], [0, 1], 1)
    # Break the cap at one tail without changing the other component.
    z, p, q, r, t = d.caps[0]
    u, v, w, x = d.tail[-1]
    edit(g, [(z, t), (v, w)], [(z, v), (t, w)])
    hits = all_starts(g, 1)
    assert hits == {f: c.root for f in c.votes}
    assert 2*len(hits) < len(g)

    # Every point of the 4-clique component must be included in the count.
    g, (c,) = make([0], [0], [0], 1)
    extra = set(range(len(g), len(g)+4))
    g.extend([extra-{a} for a in sorted(extra)])
    hits = all_starts(g, 1)
    assert hits == {f: c.root for f in c.votes}
    assert 2*len(hits) == len(g)-4
    print("crossed types, defective summand, extra clique, starts", 4*cost(1)+4)


if __name__ == "__main__":
    shifts()
    defects()
    switches()
