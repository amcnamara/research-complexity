"""Check the exit selection and the rotations of the split grid independently."""
from collections import deque
from itertools import product


def distances(g, x):
    d, q = {x: 0}, deque([x])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d


def unit(m):
    # End sites 0, r. Consecutive cubes use the deleted edge 000--001.
    r = 8*m+1
    g = {i: set() for i in range(r+1)}

    def edge(a, b):
        g.setdefault(a, set()).add(b)
        g.setdefault(b, set()).add(a)

    prev = 0
    for i in range(m):
        z = 1+8*i
        for u, bit in product(range(8), (1, 2, 4)):
            v = u ^ bit
            if v > u and (u, v) != (0, 1):
                edge(z+u, z+v)
        edge(prev, z)
        prev = z+1
    edge(prev, r)
    edge(r, 0)
    assert all(len(g[v]) == (2 if v in (0, r) else 3) for v in g)
    eccentricity = max(distances(g, 0).values())
    diameter = max(max(distances(g, v).values()) for v in g)
    assert (eccentricity, diameter) == ((4, 4) if m == 1 else (5, 7))
    for v in range(1, r):
        assert any(v != x and len(g[x] & g[v]) >= 2 for x in range(1, r))
    # Long paths realize the two external directions without shortcuts.
    for j in range(12):
        edge(-j, -j-1)
        edge(r+j, r+j+1)
    paths = [distances(g, site) for site in (0, r)]
    max_d = ties = 0
    for f in range(r+1):
        L = distances(g, f)
        d = min(L[0], L[r])
        max_d = max(max_d, d)
        assert abs(L[0]-L[r]) == 1
        target = 0 if L[0] == d else r
        assert min(p[f] for p in paths) == d
        active = {x for x in g if L[x] == d+8}
        for i in range(d+7, d-1, -1):
            active = {x for x in g if L[x] == i and g[x] & active}
            if i == d+1:
                following = active
        if len(active) != 1:
            ties += 1
            special = {y for y in following if active - g[y]}
            active = {x for x in active if g[x] & special}
        assert active == {target}
    assert max_d == m+2
    print("cubes, starts, ambiguous before refinement, maximum d", m, r+1, ties, max_d)


# Directions around each vertex in counterclockwise order.
STEPS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def rotation(w, h, opposite):
    points = set(product(range(w), range(h)))
    pair, out = {}, {x: set() for x in points}

    def direction(x, y):
        return STEPS.index((y[0]-x[0], y[1]-x[1]))

    def join(u, v):
        assert u != v and u not in pair and v not in pair
        pair[u], pair[v] = v, u

    # Clipping skips missing corners but keeps the stubs at surviving ones.
    for a in (0, 1):
        anchors = {(x-(x-a) % 2, y-(y-a) % 2) for x, y in points}
        for x, y in anchors:
            cycle = [(x, y), (x+1, y), (x+1, y+1), (x, y+1)]
            if opposite and a == 1:
                cycle.reverse()
            live = [i for i in range(4) if cycle[i] in points]
            for i, j in zip(live, live[1:]+live[:1]):
                u, v = cycle[i], cycle[j]
                e = direction(u, cycle[(i+1) % 4])
                f = direction(v, cycle[j-1])
                out[u].add(e)
                join((u, e), (v, f))
    assert len(pair) == 4*w*h
    turn = {}
    for u, outgoing in out.items():
        assert len(outgoing) == 2
        first = [a for a in outgoing if (a+1) % 4 in outgoing]
        if not first:
            return False
        a, = first
        join((u, 4), (u, 5))
        for k in range(2):
            i = a+2*k
            v = [(u, 4+k), (u, i % 4), (u, (i+1) % 4)]
            turn.update(zip(v, v[1:]+v[:1]))
    # Every hub has a cyclic order. Trace each face on directed edge ends.
    follow = {x: turn[y] for x, y in pair.items()}
    assert set(follow) == set(follow.values()) and len(follow) == 6*w*h
    faces = 0
    while follow:
        x = next(iter(follow))
        while x in follow:
            x = follow.pop(x)
        faces += 1
    assert 2*w*h-3*w*h+faces == 2
    return True


if __name__ == "__main__":
    for size in (1, 2):
        unit(size)
    for width, height in product(range(1, 21), repeat=2):
        assert rotation(width, height, True)
        assert not rotation(width, height, False)
    print("rectangles and equal-orientation controls", 400, 400)
