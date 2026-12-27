"""Verify the full maps on K4 minus one edge at range two.

An Alice factor is a truth table on 32 address words. A Bob factor is
an affine linear form in 10 independent table bits. Products store all
11 coefficients separately for each possible address word.
"""
from collections import Counter, defaultdict
from itertools import product

G = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
rows = list(product(range(2), repeat=len(G)))
unit = (1 << len(rows))-1
one = 1 << (2*len(G))


def value(f):
    a, b = f
    return sum(a << (i*len(rows)) for i in range(b.bit_length()) if (b >> i) & 1)


def guest():
    # Index vertex zero has degree two. Its tuples are connected
    # to the charge tree. The extra terminal has guest number zero.
    stars = [[i for i, e in enumerate(G) if v in e] for v in range(4)]
    leaves = defaultdict(list)
    wanted = {0: 0}
    edges = []

    def new(expected=0):
        x = len(wanted)
        wanted[x] = expected
        return x

    for v, star in enumerate(stars):
        for word in product((0, 1), repeat=len(star)):
            selected = sum(1 << i for i, row in enumerate(rows)
                           if tuple(row[e] for e in star) == word)
            form = one if v == 0 else 0
            for e, b in zip(star, word):
                form ^= 1 << (2*e+b)
            x = new(value((selected, form)))
            for e, b in zip(star, word):
                leaves[v, e, b].append((x, selected))
            if v == 0:
                leaves["charge"].append((x, selected))

    def tree(items, form):
        if len(items) == 1:
            return items[0]
        m = len(items)//2
        x, a = tree(items[:m], form)
        y, b = tree(items[m:], form)
        assert not a & b
        u = new()
        edges.extend([(x, u, (a, form)), (y, u, (b, form))])
        return u, a ^ b

    for e, (v, w) in enumerate(G):
        for b in (0, 1):
            form = 1 << (2*e+b)
            x, a = tree(leaves[v, e, b], form)
            y, c = tree(leaves[w, e, b], form)
            assert a == c
            edges.append((x, y, (a, form)))
    root, mask = tree(leaves["charge"], one)
    assert mask == unit
    edges.append((0, root, (unit, one)))
    assert len({frozenset((x, y)) for x, y, f in edges}) == len(edges)
    assert max(Counter(u for x, y, f in edges for u in (x, y)).values()) == 3
    return edges, wanted


N, E, S, W = (0, -1), (1, 0), (0, 1), (-1, 0)
ports = {N: (3, 0), E: (6, 3), S: (3, 6), W: (0, 3)}
center = (3, 3)


def run(edges, wanted):
    # Allocate the coarse paths. Each connector records its two ports.
    cells = defaultdict(dict)
    assigned = Counter()
    home = {(3*v+1, 0): v for v in wanted}

    def give(z, d, f):
        assert d not in cells[z]
        cells[z][d] = f

    def track(v):
        offset = [1, 0, 2][assigned[v]]
        assigned[v] += 1
        return 3*v+offset

    def segment(p, q):
        x, y = p
        u, v = q
        assert x == u or y == v
        dx, dy = (u > x)-(u < x), (v > y)-(v < y)
        while (x, y) != q:
            yield (x, y), (x+dx, y+dy), (dx, dy)
            x, y = x+dx, y+dy

    for row, (v, w, f) in enumerate(edges, 1):
        a, b = track(v), track(w)
        path = [(3*v+1, 0), (a, 0), (a, row), (b, row), (b, 0), (3*w+1, 0)]
        for z, t in zip(path, path[1:]):
            for p, q, (dx, dy) in segment(z, t):
                give(p, (dx, dy), f)
                give(q, (-dx, -dy), f)
    give((1, 0), N, (unit, one))
    assert assigned[0] == 1
    assert set(home) <= set(cells)
    crossings = 0
    vertices = 0
    for z, sides in cells.items():
        assert 0 <= min(z) and max(z) < 3*len(wanted)
        deg, parity, used = Counter(), Counter(), set()

        def touch(p, signal):
            assert 0 <= min(p) and max(p) <= 6
            deg[p] += 1
            parity[p] ^= signal

        def wire(f, *path):
            signal = value(f)
            for start, end in zip(path, path[1:]):
                for i, j, _ in segment(start, end):
                    key = frozenset((i, j))
                    assert key not in used
                    used.add(key)
                    touch(i, signal)
                    touch(j, signal)

        for d, f in sides.items():
            touch(ports[d], value(f))
        if len(sides) < 4:
            for d, f in sides.items():
                wire(f, ports[d], center)
        else:
            assert z not in home
            crossings += 1
            a, b = sides[N]
            c, d = sides[W]
            assert sides[S] == (a, b) and sides[E] == (c, d)
            p, r, q, s = (1, 1), (5, 1), (1, 5), (5, 5)
            u, v = (1, 3), (5, 3)
            wire((a, b), ports[N], (1, 0), p)
            wire((c, d), ports[W], (0, 5), q)
            wire((a, b), ports[S], (5, 6), s)
            wire((c, d), ports[E], (6, 1), r)
            wire((a, d), p, r)
            wire((c, b), q, s)
            wire((a, b ^ d), p, u)
            wire((c, b ^ d), q, u)
            wire((a ^ c, b ^ d), u, v)
            wire((a ^ c, d), v, r)
            wire((a ^ c, b), v, s)
            assert sum(k == 3 for k in deg.values()) == 6
        vertices += len(deg)
        assert max(deg.values()) <= 3
        for i in deg:
            expected = wanted[home[z]] if z in home and i == center else 0
            assert parity[i] == expected
    print("guest", len(wanted), "vertices", len(edges), "edges, square side",
          21*len(wanted), "used vertices", vertices, "crossings", crossings)


if __name__ == "__main__":
    edges, wanted = guest()
    run(edges, wanted)
    run(edges[::-1], wanted)
