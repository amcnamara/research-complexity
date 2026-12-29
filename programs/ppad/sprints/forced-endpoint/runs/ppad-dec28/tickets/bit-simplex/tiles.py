"""Finite checks for the signed planar embedding. Run with Python 3, no packages."""
from collections import Counter
from functools import cache
from itertools import product

D, LOW, HIGH = 16, 7, 8
SW, SE, NE, NW = (0, 0), (D, 0), (D, D), (0, D)
# Side indices go counterclockwise, starting on the bottom.
CORNERS = SW, SE, NE, NW, SW
# Enumerate each side including its first corner but excluding its last.
RIM = tuple(
    ((x + i * ((u - x) // D), y + i * ((v - y) // D)), side)
    for side, ((x, y), (u, v)) in enumerate(zip(CORNERS, CORNERS[1:]))
    for i in range(D)
)


def boundary(word):
    labels = {}
    for (x, y), side in RIM:
        index = x if side % 2 == 0 else y
        direction = 1 if side < 2 else -1
        labels[x, y] = (word[side] * direction * {LOW: 1, HIGH: 2}.get(index, 0)) % 3
    return labels


def linf(p, q):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]))


@cache
def tile(word):
    rim = boundary(word)
    points = list(product(range(D + 1), repeat=2))
    if sum(word):
        assert sum(map(abs, word)) == 1
        return {p: rim.get(p, 0) for p in points}

    lifts = {}
    h = 0
    for p, _ in RIM:
        h += (rim[p] - h + 1) % 3 - 1
        lifts[p] = h
    assert h == 0
    assert all(abs(h - k) <= linf(p, q)
               for p, h in lifts.items() for q, k in lifts.items())
    cap = max(lifts.values())
    heights = {p: min(cap, min(h + linf(p, q) for q, h in lifts.items())) for p in points}
    assert all(heights[p] == h for p, h in lifts.items())
    return {p: k % 3 for p, k in heights.items()}


def sign(a, b, c):
    if a == b or b == c or c == a:
        return 0
    return 1 if (b - a) % 3 == 1 else -1


def square(a, b, c, d, flip):
    # a,b,c,d in counterclockwise order from southwest.
    if flip:
        return sign(a, b, c), sign(a, c, d)
    return sign(a, b, d), sign(c, d, b)


def check_tiles():
    words = [w for w in product((-1, 0, 1), repeat=4)
             if not sum(w) or sum(map(abs, w)) == 1]
    assert len(words) == 27
    for w in words:
        f = tile(w)
        assert all(f[p] == v for p, v in boundary(w).items())
        hits = []
        for x, y in product(range(D), repeat=2):
            colours = f[x, y], f[x + 1, y], f[x + 1, y + 1], f[x, y + 1]
            signs = [[s for s in square(*colours, flip) if s] for flip in (False, True)]
            assert signs[0] == signs[1]
            if not sum(w):
                assert len(set(colours)) < 3
            hits.extend(signs[0])
        assert hits == ([sum(w)] if sum(w) else [])
    seams = 0
    for w, v in product(words, repeat=2):
        a, b = tile(w), tile(v)
        if w[1] == -v[3]:
            assert all(a[D, i] == b[0, i] for i in range(D + 1))
            seams += 1
        if w[2] == -v[0]:
            assert all(a[i, D] == b[i, 0] for i in range(D + 1))
            seams += 1
    print(f"{len(words)} tiles, both diagonals of each square, {seams} compatible ordered seams")


def cut(a, b, k):
    return int(a <= k < b) - int(b <= k < a)


def ports(s, p, i, j):
    # One row query and one column query, each followed by mutuality.
    dest = s[j] if p[s[j]] == j else j
    src = p[i] if s[p[i]] == i else i
    return (cut(src, i, j - 1) + int(i == j == 0), -cut(j, dest, i),
            -cut(src, i, j), cut(j, dest, i - 1))


def check_graph(s, p):
    assert p[0] == 0 and s[0] and p[s[0]] == 0
    n = len(s)
    # Independent enumeration of the edge relation, including loops.
    edges = [(u, v) for u, v in product(range(n), repeat=2) if s[u] == v and p[v] == u]
    ins, outs = Counter(v for u, v in edges), Counter(u for u, v in edges)
    expected = {v: ins[v] - outs[v] for v in range(1, n) if ins[v] != outs[v]}
    for i, j in product(range(n), repeat=2):
        w = ports(s, p, i, j)
        assert sum(w) == (expected.get(i, 0) if i == j else 0)
        assert sum(w) == 0 or sum(map(abs, w)) == 1
        assert w[0] == (-ports(s, p, i, j - 1)[2] if j else int(i == 0))
        assert w[3] == (-ports(s, p, i - 1, j)[1] if i else 0)
        assert i < n - 1 or w[1] == 0
        assert j < n - 1 or w[2] == 0
    return expected


def check_small():
    cases = Counter()
    for n in (2, 4):
        for s in product(range(n), repeat=n):
            if not s[0]:
                continue
            for tail in product(range(n), repeat=n-1):
                p = (0,) + tail
                if p[s[0]] == 0:
                    d = check_graph(s, p)
                    sides = {int(v >= n // 2) for v in d}
                    cases["mixed" if len(sides) > 1 else "red" if 1 in sides else "blue"] += 1
    assert sum(cases.values()) == 3074 and len(cases) == 3
    print("All valid-source pairs on 1 or 2 bits:", dict(cases))


def check_mesh(s, p):
    expected = check_graph(s, p)
    n, offset, side = len(s), 24 * len(s), 64 * len(s)
    grid = {(x, 0): 1 if x <= offset + LOW else 2 for x in range(side + 1)}
    for i, j in product(range(n), repeat=2):
        for (x, y), colour in tile(ports(s, p, i, j)).items():
            pt = offset + D*i + x, 1 + D*j + y
            assert grid.setdefault(pt, colour) == colour
    for y in range(1, side + 1):
        assert grid.get((0, y), 0) == grid.get((side-y, y), 0) == 0
    hits = []
    for y in range(side):
        row = [grid.get((x, y), 0) for x in range(side - y + 1)]
        above = [grid.get((x, y+1), 0) for x in range(side - y)]
        for x in range(side-y):
            signs = [sign(row[x], row[x+1], above[x])]
            if x+1 < len(above):
                signs.append(sign(above[x+1], above[x], row[x+1]))
            for orientation in filter(None, signs):
                v = (x - offset) // D
                assert v == (y - 1) // D and (x >= side // 2) == (v >= n // 2)
                hits.append((v, orientation))
    assert sorted(hits) == sorted(expected.items())
    return grid


def controls():
    # Program controls, an isolated vertex, an interior crossing and three blue endpoints.
    examples = [
        [(0, 1)], [(0, 4), (5, 6)], [(0, 1), (2, 4), (4, 2)],
        [(0, 4), (1, 2)], [(0, 1), (2, 4)], [(0, 6), (1, 5), (4, 7)],
        [(0, 3), (2, 1)], [(0, 5), (6, 2), (2, 7), (7, 6)],
    ]
    crossing = False
    for edges in examples:
        s, p = list(range(8)), list(range(8))
        for u, v in edges:
            s[u], p[v] = v, u
        if edges == [(0, 1)]:
            s[7] = p[7] = 0
        crossing |= any(all(ports(s, p, i, j)) for i, j in product(range(8), repeat=2))
        check_mesh(s, p)
    assert crossing
    # Adverse refinement in the collar of the red two-vertex control.
    g = check_mesh([1, 1], [0, 0])
    x = 24 * 2 + LOW
    a, b, c, d = (g[x, 0], g[x+1, 0], g[x+1, 1], g[x, 1])
    assert square(a, b, c, d, False) == (0, 0) and x+1 < 64
    assert [sign(a, b, 0), sign(a, 0, d), sign(c, d, 0), sign(c, 0, b)] == [1, 0, -1, 0]
    print("9 whole meshes. A forbidden midpoint label adds two opposite blue triangles.")


if __name__ == "__main__":
    check_tiles()
    check_small()
    controls()
