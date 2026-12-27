"""Integer tests for the minor of the already fixed eight-port family."""

from collections import defaultdict
from itertools import product

from route import WIDTH, build


def inside(x, q, k):
    return 100*q <= 1000*(x*k % q) <= 400*q


def exhaustive(q, k):
    """All horizontal edges at once. Transposition gives the vertical ones."""
    assert q >= 1000*k
    points = [x for x in range(q) if inside(x, q, k)]
    left = [x for x in points if inside(x+1, q, k)]
    hits = 0
    for y in points:
        seen = set()
        v = 1000*(k*y % q)
        for x in left:
            u = 1000*(k*x % q)
            plus = (v <= 155*q and u >= 250*q) or (v >= 345*q and u < 250*q)
            mid = (x+1+2*y if plus else x-2*y) % q
            assert not inside(mid, q, k) and mid not in seen
            assert (mid-2*y if plus else mid+2*y+1) % q == x+1
            seen.add(mid)
            # Adverse control. Choosing the plus sign everywhere hits the grid.
            hits += inside(x+1+2*y, q, k)
    assert hits
    print("q,k", q, k, "unit paths", len(left)*len(points), "always-plus failures", hits)


def coarse(cell, i, k):
    a, b = cell
    if i < 2:
        return (a+2*b+i) % k, b
    return a, (b+2*a+(i-2)) % k


def check_model(k, m, remainder):
    """Use actual scale and graph. Keep grid segments as inclusive intervals."""
    q = k*100000*m**3 + remainder
    assert q//(100000*m**3) == k
    cells = list(product(range(k), repeat=2))
    _, owner, adj, wires, _, _, _ = build(WIDTH["cubic"](k), m)

    def home(z):
        return (0, 0) if owner[z] == 8*k*k else divmod(owner[z]//8, k)

    def cell_at(x, y):
        assert 0 <= x < q and 0 <= y < q and inside(x, q, k) and inside(y, q, k)
        return x*k//q, y*k//q

    # Ceil of L * (a + (i + j/m)/1000).
    def loc(a, i, j=0):
        return -(-q*((1000*a+i)*m+j)//(1000*m*k))

    verts, local, ends = defaultdict(list), defaultdict(list), defaultdict(list)
    labels = set()
    for z in range(len(adj)):
        verts[home(z)].append(z)
    for u, v, (e, j), _ in wires:
        c, d = home(u), home(v)
        if owner[u] == owner[v] or not 8*k*k <= e < 12*k*k:
            assert c == d
            local[c].append((u, v))
            continue
        i = e % 4
        assert d == coarse(c, i, k) and (c, i, j) not in labels
        labels.add((c, i, j))
        a, b = c
        x, y = ((loc(a, 120), loc(b, 120, j)), (loc(a, 360), loc(b, 380, j)),
                (loc(a, 110), loc(b, 145, j)), (loc(a, 390), loc(b, 360, j)))[i]
        xx, yy = ((x+2*y) % q, y) if i < 2 else (x, (y+2*x) % q)
        assert cell_at(x, y) == c and cell_at(xx, yy) == d
        ends[c].append((y, x, u))
        ends[d].append((yy, xx, v))
    assert len(labels) == 4*k*k*m

    # Each segment owns its endpoints. Only the turn at the end of the
    # same vertical column can share a point with its horizontal extension.
    vertical, horizontal, rails = defaultdict(list), defaultdict(list), {}
    for c in cells:
        a, b = c
        assert len(verts[c]) <= 34*m**3 and len(local[c]) <= 51*m**3
        left = sorted(p for p in ends[c] if p[1] < loc(a, 150))
        right = sorted(p for p in ends[c] if p[1] >= loc(a, 160))
        assert len(left) == len(right) == 4*m
        for side in (left, right):
            assert len({p[0] for p in side}) == len(side)
        ports = {v: (x, y) for y, x, v in ends[c]}
        assert len(ports) == 8*m
        order = [v for _, _, v in left] + [v for v in verts[c] if v not in ports]
        order += [v for _, _, v in reversed(right)]
        assert len(set(order)) == len(order) == len(verts[c])
        for t, v in enumerate(order):
            x, low = loc(a, 150)+t, loc(b, 104)
            high = low + len(local[c])
            assert x < loc(a, 160) and high < loc(b, 106)
            if v in ports:
                tip, y = ports[v]
                assert high < y and (tip < x if tip < loc(a, 150) else x < tip)
                high = y
                horizontal[c].append((y, min(x, tip), max(x, tip), v))
            assert cell_at(x, low) == cell_at(x, high) == c
            rails[v] = x, low, high
            vertical[c].append((x, low, high, v))

    for c in cells:
        d = coarse(c, 0, k)
        for i, (u, v) in enumerate(local[c]):
            y = loc(c[1], 104)+i
            endpoints = []
            for z in (u, v):
                x, low, high = rails[z]
                assert low <= y <= high
                image = (x+2*y) % q
                assert cell_at(image, y) == d and image >= loc(d[0], 350)
                endpoints.append(image)
            assert endpoints[0] != endpoints[1]
            horizontal[d].append((y, min(endpoints), max(endpoints), None))

    for c in cells:
        assert len({x for x, _, _, _ in vertical[c]}) == len(vertical[c])
        rows = defaultdict(list)
        for y, x0, x1, z in horizontal[c]:
            for a, b in rows[y]:
                assert b < x0 or x1 < a
            rows[y].append((x0, x1))
            hits = [v for x, lo, hi, v in vertical[c] if x0 <= x <= x1 and lo <= y <= hi]
            assert hits == ([] if z is None else [z])
    assert sum(map(len, local.values())) + len(labels) == len(wires)
    print("k,m,q", k, m, q, "branches", len(rails), "edges", len(wires),
          "external", len(labels))


if __name__ == "__main__":
    for size, side in ((1000, 1), (2001, 2), (3002, 3)):
        exhaustive(size, side)
    for example in ((1, 2, 0), (2, 2, 1), (3, 2, 799999), (2, 3, 137)):
        check_model(*example)
