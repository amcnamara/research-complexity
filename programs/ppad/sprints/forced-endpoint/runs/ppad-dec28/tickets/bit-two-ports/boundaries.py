"""Supplied-answer and boundary comparisons on synthetic square grids."""

from functools import cache
from itertools import combinations, product

from copies import first_square, sign, tiles
from refine import A, B, C, D, sides, blank, entry, neighbor


def face(word):
    return (1 if (word[1]-word[0]) % 3 == 1 else -1) if len(set(word)) == 3 else 0


def measure(s, data):
    """Return signed port positions, signed face addresses and full words."""
    ring = tiles["rim"](0, 0, s, s)
    ports = {k: v for k, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1]))
             if (v := sign(data.get(a, 2), data.get(b, 2)))}
    faces, words = {}, {}
    cells = {(x-dx, y-dy) for x, y in data for dx, dy in product(range(2), repeat=2)
             if 0 <= x-dx < s and 0 <= y-dy < s}
    for x, y in cells:
        a, b, c, d = (data.get(pt, 2) for pt in
                      ((x, y), (x+1, y), (x+1, y+1), (x, y+1)))
        for u, word in enumerate(((a, b, c), (a, c, d))):
            if z := face(word):
                faces[x, y, u] = z
                words[x, y, u] = word
    assert len(ports) <= 2
    charge = sum(ports.values())
    assert charge == sum(faces.values())
    assert abs(charge) == (0 if not faces else 2-len(faces) % 2)
    return ports, faces, words


def answer(s):
    return {(s//2, s//2): 0, (s//2+1, s//2+1): 1}


def check_answer(s, words):
    assert words[s//2, s//2, 0] == (0, 2, 1)
    assert words[s//2, s//2, 1] == (0, 1, 2)


def patch(s, positions, bit):
    left, right = answer(s), {}
    for i in positions:
        y = 4*i+2
        for data, x in ((left, s), (right, 0)):
            data[x, y] = bit
            data[x, y+1] = 1-bit
    lp, lf, lw = measure(s, left)
    rp, rf, _ = measure(s, right)
    m = len(positions)
    assert len(lf) == m+2 and len(rf) == m
    check_answer(s, lw)
    assert len(lp) == len(rp) == m
    assert sum(lp.values()) == (1-2*bit)*m == -sum(rp.values())
    return sum(rp.values())


def corner(s, x, y):
    if y == 0:
        return {s-1: 0, s: 1}.get(x, 2)
    if x == s:
        return 1 if y <= 2 else 2
    if y == s:
        return {s//2-1: 0, s//2: 1}.get(x, 2)
    if x == 0:
        return 2
    return int((x == s-1 and y >= 2) or (y == s-1 and x >= s//2))


def template(s, kind, x, y):
    """Only constant many intervals on each wall, even for variable side."""
    if kind == entry:
        return corner(s, x, y)
    if kind == neighbor:
        return 1 if x == 0 and y <= 2 else 2
    data = []
    a, b = s//2-1, s//2
    starts = ((a, 0, b, 0), (s, a, s, b), (b, s, a, s), (0, b, 0, a))
    for i, sg in enumerate(kind):
        if sg:
            u, v, r, z = starts[i]
            # At the first endpoint of each crossing the value is the
            # second endpoint value of the preceding crossing.
            if (x, y) == (u, v):
                return int(sg < 0)
            if (x, y) == (r, z):
                return int(sg > 0)
            data.append((i*s+(a if i < 2 else b)+1, int(sg > 0)))
    if x in (0, s) or y in (0, s) or not data:
        return 2
    if len(data) == 1:
        return 2
    if y == 1:
        k = x
    elif x == s-1:
        k = s+y
    elif y == s-1:
        k = 3*s-x
    elif x == 1:
        k = 4*s-y
    else:
        return 0
    return data[0][1] if data[0][0] <= k < data[1][0] else data[1][1]


@cache
def paint(s, kind):
    data = {(x, y): v for x, y in product(range(s+1), repeat=2)
            if (v := template(s, kind, x, y)) != 2}
    if kind == entry and s == 36:
        assert all(data.get((x, y), 2) == first_square(x, y)
                   for x, y in product(range(s+1), repeat=2))
    if isinstance(kind, tuple) and (len([a for a in kind if a]) < 2 or sum(kind) == 0):
        assert data == {k: v for k, v in tiles["ordinary"](s, kind).items() if v != 2}
    return data


def same_ports(s, bit):
    # Two columns touching the seam in a board with three boxes per half.
    # Column indices are relative: left 0, right 1. All other boxes are blank.
    # Last crossing goes from right to left if bit is zero.
    kinds = {(0, 0): entry, (1, 0): neighbor,
             (0, 1): sides(A, B), (1, 1): sides(D, C),
             (0, 2): sides(None, B) if bit else sides(B),
             (1, 2): (1, 0, 0, 1) if bit else sides(A, D)}
    grid = {}
    for b, kind in kinds.items():
        if kind == (1, 0, 0, 1):
            # Two entrances. Keep the whole interior at label 2.
            data = {p: v for k in (sides(A), sides(D)) for p, v in paint(s, k).items()}
        else:
            data = dict(paint(s, kind))
        if b == (0, 2):
            data.update(answer(s))
        grid[b] = data
    for x in range(2):
        for y in range(3):
            data = grid[x, y]
            for u in range(s+1):
                assert data.get((s*x, u), 2) == 2
                if x == 0:
                    assert data.get((s, u), 2) == grid[1, y].get((0, u), 2)
                if y:
                    assert data.get((u, 0), 2) == grid[x, y-1].get((u, s), 2)
                else:
                    assert data.get((u, 0), 2) == {s-1: 0, s: 1}.get(u+s*x, 2)
                if y == 2:
                    assert data.get((u, s), 2) == 2

    summary, lists, occupancy = {}, {}, {}
    for b, data in grid.items():
        ports, faces, words = measure(s, data)
        if b == (0, 2):
            check_answer(s, words)
        lists[b] = tuple(sorted(ports))
        occupancy[b] = len(faces)
        summary[b] = sum(ports.values())
    assert summary[0, 2] == 1-2*bit and summary[1, 2] == 2*bit
    assert not any(z for (_, j), z in summary.items() if j < 2)
    interior = {p: v for p, v in grid[0, 2].items() if 0 < min(*p) and max(*p) < s}
    return lists, interior, occupancy


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    count = 0
    for n in range(4):
        m, s = 1 << n, 36 << n
        for k in (1, 2):
            for active in combinations(range(m), k):
                for b in (0, 1):
                    change = patch(s, active, b)
                    for sinks in (1, 2, 5):
                        base = sinks if b else 1-sinks
                        assert (base+change > 0) == bool(b)
                    count += 1
    print(count, "detached seam fixtures with fixed answer")
    for s in (36, 72, 144):
        first, second = (same_ports(s, z) for z in (0, 1))
        assert first[:2] == second[:2] and first[2] != second[2]
        print("side", s, "identical port locations and supplied-box interior, opposite votes")
        # Compare compact ring selection with the original cyclic carry.
        for p, q in product(range(4), repeat=2):
            if p != q:
                paint(s, sides(p, q))
        paint.cache_clear()
