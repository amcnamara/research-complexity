"""Literal projections, nonuniform address choices, seam signs and mixed controls."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bit-shallow-labels"))
from check_layout import row
from controls import const, edge_census, patch
from layout import description, tiles


def number(bits):
    return int("".join(map(str, bits)), 2)


def instance(b, u, x, y, s):
    n = len(x)
    succ = [row((1,), lambda h: b & h), row((1,), lambda h: 1-h), row((1,), int)]
    pred = [const(0), row((2,), int), const(0)]
    for i in range(n):
        succ.append(row((1, 3+(i+s) % n),
                        lambda h, z: z ^ y[i] ^ u[i] if h else x[i]))
        pred.append(row((2,), lambda t: t & x[i]))
    z = tuple(x[(i+s) % n] ^ y[i] ^ u[i] for i in range(n))
    return (succ+pred, number((0, 1, 0)+x), number((b, 0, 1)+z))


def full(tile):
    hits = []
    for i, j in product(range(16), repeat=2):
        a, b, c, d = (i, j), (i+1, j), (i+1, j+1), (i, j+1)
        for triangle in ((a, b, d), (c, d, b)):
            sign = tiles.sign(*(tile[p] for p in triangle))
            if sign:
                hits.append((triangle, sign))
    return hits


def perimeter(tile):
    rim = [pt for pt, _ in tiles.RIM]
    return sum(int((tile[u], tile[v]) == (1, 2))-int((tile[u], tile[v]) == (2, 1))
               for u, v in zip(rim, rim[1:]+rim[:1]))


def fibres(v, uneven):
    if not uneven:
        return range(4*v, 4*v+4)
    # Consecutive pairs have one and seven addresses instead of four each.
    base = 8*(v//2)
    return range(base+1, base+8) if v % 2 else range(base, base+1)


class Sparse:
    def __init__(self, edges):
        self.proposals = dict(edges)

    def __getitem__(self, v):
        return self.proposals.get(v, v)


def chosen(h, end, x, uneven):
    ids = fibres(end, uneven)
    a = ids[number(x) % len(ids)]
    mid = fibres(h, uneven)[-1]
    return a, Sparse([(0, mid), (mid, a)]), Sparse([(mid, 0), (a, mid)])


def adaptive(tile, triangle):
    # The first reply determines which of the other two sites is read next.
    a, b, c = triangle
    order = (a, b, c) if tile[a] == 1 else (a, c, b)
    return order, tuple(tile[t] for t in order)


def supplied(b, u, x, y, s, target, h, end):
    assert end == target
    n = len(x)
    tests = 0
    for uneven in (False, True):
        v, f, g = chosen(h, end, x, uneven)
        assert v >> (n+4) == b
        tile = tiles.tile(tiles.ports(f, g, v, v))
        [(triangle, sign)] = full(tile)
        assert sign == perimeter(tile) == 1
        sites, replies = adaptive(tile, triangle)
        assert set(replies) == {0, 1, 2}
        for j in range(n):
            xx = x[:j]+(1-x[j],)+x[j+1:]
            _, h1, w1 = instance(b, u, xx, y, s)
            assert w1 != target
            _, f1, g1 = chosen(h1, w1, xx, uneven)
            for cell in fibres(target, uneven):
                other = tiles.tile(tiles.ports(f1, g1, cell, cell))
                assert perimeter(other) == 0
                if cell == v:
                    assert tuple(other[t] for t in sites) != replies
            tests += 1
    return tests


def runs(n):
    m = n+3
    words = list(product((0, 1), repeat=n))
    pairs = list(product(words, repeat=2))
    literals = set(zip(*(x+y for x, y in pairs)))
    literals.update(tuple(1-v for v in col) for col in list(literals))
    fixed = tested = true = 0
    for b, u in product((0, 1), words):
        target = number((b, 0, 1)+u)
        signature = None
        for s in range(n):
            matrix = []
            for x, y in pairs:
                rows, h, end = instance(b, u, x, y, s)
                data = description(m, 2, rows)
                matrix.append(data)
                edge_census(rows, [(0, h), (h, end)], set(range(m)))
                equal = y == x[s:]+x[:s]
                assert equal == (end == target)
                patch(rows, target, [1] if equal else [])
                fixed += 1
                if equal:
                    true += 1
                    tested += supplied(b, u, x, y, s, target, h, end)
            profile = [None if len(set(col)) == 1 else col for col in zip(*matrix)]
            assert all(col is None or col in literals for col in profile)
            if signature is None:
                signature = profile
            assert signature == profile  # Every nonconstant column is the same literal.
    return fixed, true, tested


def signs():
    total = 0
    # Already checked independently of the new restrictions by the parent.
    for w in product((-1, 0, 1), repeat=4):
        if sum(w) and sum(map(abs, w)) != 1:
            continue
        tile = tiles.tile(w)
        assert sum(w) == perimeter(tile) == sum(t for _, t in full(tile))
    for m in range(3, 7):
        for mixed in (False, True):
            keep = [row((i,), int) for i in range(2, m)]
            first = row((2,), int) if mixed else const(0)
            rows = [first, const(1)]+keep+[const(0), const(0)]+keep
            edges = [(z, (int(mixed and z >= 1 << (m-3)) << (m-1))+(1 << (m-2))+z)
                     for z in range(1 << (m-2))]
            edge_census(rows, edges, set(range(m)))
            colours = set()
            for x, y in edges:
                for v, sign in ((x, -1), (y, 1)):
                    patch(rows, v, [sign] if v else [])
                    if v:
                        colours.add(v >> (m-1))
                    total += 1
            assert colours == ({0, 1} if mixed else {0})
    tiles.controls()
    print("blue and mixed control patches", total)


if __name__ == "__main__":
    counts = list(zip(*(runs(n) for n in [1, 2, 3])))
    print("graphs and target patches, equalities, readdressed flip tests", *map(sum, counts))
    signs()
