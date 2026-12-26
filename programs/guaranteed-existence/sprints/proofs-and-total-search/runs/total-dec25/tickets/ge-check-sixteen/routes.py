"""Pyramid pressure tests. Transition DP for isolation and independent
enumeration of junction offsets with symbolic labels on the routes.
"""

from collections import Counter
from itertools import product


def isolation(m):
    # Keep the cheapest marks leading to each exact reachable set.
    costs = {1: 0}
    for d in range(1, m):
        layer = {}
        for prev, k in costs.items():
            possible = prev | (prev << 1)
            current = possible
            while current:
                value = k + (possible ^ current).bit_count()
                layer[current] = min(value, layer.get(current, value))
                current = (current-1) & possible
        costs = layer
        assert all(k+mask.bit_count() >= d+1 for mask, k in costs.items())
        assert all(costs[1 << i] == d for i in range(d+1))
    print("height", m, "reachable nonempty sets", len(costs), "least isolation", costs[1])


def walk(a, b, length, early):
    move = b-a
    assert 0 < move < length
    steps = [1]*move+[0]*(length-move)
    if not early:
        steps.reverse()
    path = [a]
    for s in steps:
        path.append(path[-1]+s)
    assert path[-1] == b
    return path


def adjacent(K):
    # Translate by the base position of any fixed parent. Its two
    # child labels are 0,1 and its neighbor's are 1,2.
    length = 4*K
    contacts = 0
    for u, v, x, y, z in product(range(K), repeat=5):
        a, b = u, 2*K+v
        c, e, f = K+x, 3*K+y, 5*K+z
        assert e < 4*K
        routes = [walk(a, c, length, False), walk(a, e, length, True),
                  walk(b, e, length, False), walk(b, f, length, True)]
        for t in range(1, length+1):
            l, r, q, s = (path[t] for path in routes)
            assert l < min(r, q) and max(r, q) < s
            contacts += int(r == q and t < length)
    print("adjacent offsets", K, "choices", K**5, "same-child meetings", contacts)


def request(m, K, d, j):
    # Find every position which could explain a hit, before any draw.
    L = 4*K
    band, t = divmod(d, L)
    points = {(band, j)}
    if t:
        if band >= m-1:
            return set()
        points.update([(band, j-t), (band+1, j), (band+1, j+L-t)])
    req = set()
    for k, p in points:
        i, offset = divmod(p-k*K, 2*K)
        if 0 <= i <= k < m and offset < K and (k or offset == 0):
            req.add(((k, i), offset))
    assert len(req) <= 4
    return req


def placement(m, K, extra):
    L = 4*K
    n = (m-1)*L+1+extra
    assert m == (n+L-1)//L
    nodes = [(d, i) for d in range(m) for i in range(d+1)]
    board = [(d, i) for d in range(n) for i in range(d+1)]
    req = {pt: request(m, K, *pt) for pt in board}
    contacts = Counter()
    for seed in product(range(K), repeat=len(nodes)-1):
        offset = dict(zip(nodes, (0,)+seed))
        p = {(d, i): d*K+2*K*i+offset[d, i] for d, i in nodes}
        hubs = {(d*L, k): (d, i) for (d, i), k in p.items()}
        cells = hubs.copy()
        for (d, i), a in p.items():
            if d == m-1:
                continue
            for side in (0, 1):
                goal = d+1, i+side
                path = walk(a, p[goal], L, side)
                for t, pos in enumerate(path[1:], 1):
                    assert cells.setdefault((d*L+t, pos), goal) == goal
        for pt, goal in cells.items():
            d, i = pt
            assert i <= d < n
            hit = {v for v, s in req[pt] if offset[v] == s}
            covered = hit | {(k+1, j+side) for k, j in hit for side in (0, 1)}
            assert goal in covered
            children = [cells.get((d+1, i+b)) for b in (0, 1)]
            k, j = goal
            if pt not in hubs:
                assert goal in children
                contacts["route"] += 1
            elif k < m-1:
                assert children == [(k+1, j), (k+1, j+1)]
                contacts["internal"] += 1
            else:
                assert children == [None, None]
                contacts["leaf" if d == n-1 else "premature"] += 1
        assert cells[0, 0] == (0, 0)
    print("m,K,n", m, K, n, "draws", K**(len(nodes)-1), dict(contacts))


if __name__ == "__main__":
    isolation(12)
    for spacing in (1, 2, 3, 5, 8):
        adjacent(spacing)
    for side, spacing in [(1, 2), (3, 3), (4, 2)]:
        for padding in (0, 4*spacing-1):
            placement(side, spacing, padding)
