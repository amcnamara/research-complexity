"""Local consistency and exact address replay for overlapping candidate squares."""
from collections import defaultdict
from itertools import product

RIM = ((-1,-1), (-1,0), (-1,1), (0,1), (1,1), (1,0), (1,-1), (0,-1))


def check(n):
    cells = list(product(range(n), repeat=2))
    path = [(y, x if y % 2 == 0 else n-1-x) for y, x in cells]
    index = {v: i for i, v in enumerate(path)}
    prev = dict(zip(path[1:], path))
    nxt = dict(zip(path, path[1:]))
    near, base, size = {}, {}, 0
    for v in cells:
        y, x = v
        near[v] = [w for w in ((y-1, x), (y, x-1), (y, x+1), (y+1, x))
                   if min(w) >= 0 and max(w) < n]
        base[v] = size
        size += n ** len(near[v])
    assert size == 4*n**2 + 4*(n-2)*n**3 + (n-2)**2*n**4
    tables = {v: {} for v in cells}
    # A marker key identifies a physical edge and its printed symbol.
    markers = defaultdict(lambda: defaultdict(set))
    switches = {}

    def put(v, labels, role=None):
        assert set(labels) <= set(near[v])
        row = tuple(labels.get(w, 0) for w in near[v])
        assert row not in tables[v]
        tables[v][row] = role
        digit = 0
        for w, symbol in zip(near[v], row):
            assert 0 <= symbol < n
            digit = n*digit + symbol
            if 2 <= symbol < 10:
                markers[frozenset((v, w)), symbol][v].add(role)
        if role == v:
            addr = base[v] + digit
            assert addr not in switches and addr < size
            switches[addr] = (v, row)

    for v in cells:
        for phase in (0, 1):
            if (v == path[0] and phase == 1) or (v == path[-1] and phase == 0):
                continue
            put(v, {w: phase for w in (prev.get(v), nxt.get(v)) if w is not None})

    rims = {}
    high = range(10, n)
    for c in product(range(2, n-2), repeat=2):
        y, x = c
        ring = [(y+dy, x+dx) for dy, dx in RIM]
        rims[c] = ring
        for labels in product(high, repeat=4):
            put(c, dict(zip(near[c], labels)), c)
        for j, v in enumerate(ring):
            links = {ring[j-1]: 2 + (j-1) % 8, ring[(j+1) % 8]: 2+j}
            # Exposed horizontal ports on the left and right of the patch.
            if v[1] != x:
                outside = (v[0], 2*v[1]-x)
                links[outside] = int(index[outside] > index[c])
            if c in near[v]:
                for h in high:
                    put(v, {**links, c: h}, c)
            else:
                put(v, links, c)
    assert len(switches) == (n-4)**2 * (n-10)**4
    assert len(markers) == 8*len(rims)
    for (ends, _), owners in markers.items():
        # Each marker at either end forces the identical candidate center.
        assert set(owners) == set(ends)
        assert len(set.union(*owners.values())) == 1
    for v in cells:
        for row, role in tables[v].items():
            tagged = sum(2 <= z < 10 for z in row)
            heavy = {w for w, z in zip(near[v], row) if z >= 10}
            if role is None:
                assert tagged == 0 and not heavy
            elif role == v:
                assert tagged == 0 and len(heavy) == 4
            else:
                assert tagged == 2
                assert heavy == ({role} if role in near[v] else set())

    # For each possible active coordinate build its labeling, then read the
    # selected table rows straight from the incident edge labels.
    for c in rims:
        labels = {frozenset((v, w)): int(index[v] >= index[c]) for v, w in nxt.items()}
        ring = rims[c]
        for j in range(8):
            labels[frozenset((ring[j], ring[(j+1) % 8]))] = 2+j
        # Edges strictly inside the square are exactly the rim and four spokes.
        for row in product(high, repeat=4):
            for w, h in zip(near[c], row):
                labels[frozenset((c, w))] = h
            for v in cells:
                key = tuple(labels.get(frozenset((v, w)), 0) for w in near[v])
                assert tables[v][key] == (c if v in ring or v == c else None)
                if v == c:
                    assert key == row
    print(f"side {n}, {size} input bits, {len(rims)} centers, "
          f"{len(markers)} forced marker pairs, {len(switches)} labelings replayed")


if __name__ == "__main__":
    for side in (11, 12, 13):
        check(side)
