"""Inspect constant-side tiles and their assemblies in both constructions.

Scratch coordinates below count boxes. In the mirror tests the seam separates
columns -1 and 0, and row zero is the bottom of the square.
"""

from collections import Counter, defaultdict
from itertools import product
from subprocess import check_output
from types import ModuleType

import currents


def library():
    commit = "c0b6412568df691ae070706fa38f1510439fa803"
    name = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
            "tickets/bit-succinct-seam/routing.py")
    lib = ModuleType("pinned_routing")
    exec(compile(check_output(["git", "show", commit+":"+name]), name, "exec"),
         lib.__dict__)
    return lib


tile = library()
S, E, N, W = range(4)
STEP = tile.STEP


def link(grid, a, b, sign, omit_start=False, omit_end=False):
    """Axis-parallel segment. Positive sign means forward."""
    x, y = a
    dx, dy = b[0]-x, b[1]-y
    length = abs(dx)+abs(dy)
    assert dx*dy == 0 and length and sign in (-1, 1)
    u, v = dx//length, dy//length
    direction = STEP.index((u, v))
    for j in range(length):
        p, q = (x+j*u, y+j*v), (x+(j+1)*u, y+(j+1)*v)
        if j or not omit_start:
            assert grid[p][direction] == 0
            grid[p][direction] = -sign
        if j+1 < length or not omit_end:
            assert grid[q][(direction+2) % 4] == 0
            grid[q][(direction+2) % 4] = sign


def fresh():
    return defaultdict(lambda: [0]*4)


def block(B, i, j, inward):
    """The four signs are positive into a block, negative out of it."""
    D = 8*B
    g, arcs, terminals = fresh(), {}, {}
    for d, n in enumerate(inward):
        for h in range(1, abs(n)+1):
            sign = 1 if n > 0 else -1
            if d in (N, S):
                x = ((j+(d == N)) % 2)*B+h
                y = D if d == N else -1
            else:
                y = ((i+(d == E)) % 2)*B+h
                x = (2+(d == W))*B+h
                link(g, (D if d == E else -1, y), (x, y), sign, omit_start=True)
            rank = sum(abs(z) for z in inward[:d] if z*sign > 0)+h
            assert (sign, rank) not in arcs
            arcs[sign, rank] = x, y
    for (s, rank), (x, y) in arcs.items():
        matched = (-s, rank) in arcs
        row = 2*B+rank if matched else 4*B+1
        link(g, (x, y), (x, row), s, omit_start=y in (-1, D))
        if matched and s == 1:
            link(g, (x, row), (arcs[-s, rank][0], row), s)
        if not matched:
            terminals[x, row] = s
    assert len(terminals) == abs(sum(inward))
    assert all(0 <= x < D and 0 <= y < D for x, y in g)
    return g, terminals


def add(g, expected, body, tx, ty):
    cells, ends = body
    for (x, y), port in cells.items():
        assert (tx+x, ty+y) not in g
        g[tx+x, ty+y] = port
    for (x, y), sign in ends.items():
        expected[tx+x, ty+y] = sign


def inspect(g, expected, outside=None):
    full = {}
    for (x, y), st in g.items():
        fs, _ = tile.tile(tuple(st))
        if fs:
            assert len(fs) == 1
            full[x, y] = fs[0]
        for d, sign in enumerate(st):
            if not sign:
                continue
            dx, dy = STEP[d]
            other = x+dx, y+dy
            if other not in g and outside:
                outside(x, y, d, sign)
            else:
                assert other in g and g[other][(d+2) % 4] == -sign
    assert full == expected
    return Counter(full.values())


def local():
    cnt = 0
    B, D = 2, 16
    for i, j in product(range(2), repeat=2):
        for a in product(range(-B, B+1), repeat=4):
            board, ends = block(B, i, j, a)
            actual = Counter()

            def boundary(x, y, d, sign):
                assert (y == 0, x == D-1, y == D-1, x == 0)[d]
                actual[d] += sign
            inspect(board, ends, boundary)
            assert [actual[d] for d in range(4)] == list(a)
            cnt += 1
    return cnt


def mirrored(L, B, raw):
    P = L*8*B
    grid, expected = fresh(), {}
    for (i, j), a in raw.items():
        add(grid, expected, block(B, i, j, a), 8*B*i, 8*B*j)
    for (x, y), (s, e, n, w) in list(grid.items()):
        grid[-1-x, y] = [-s, -w, -n, -e]
    for (x, y), value in list(expected.items()):
        expected[-1-x, y] = -value
    # Connect each positive or negative boundary incidence to its mirror.
    for c in range(P):
        for edge, line, d in ((0, -1-c, S), (P-1, P+c, N)):
            sign = grid.get((c, edge), tile.BLANK)[d]
            if sign:
                chain = [(c, edge), (c, line), (-1-c, line), (-1-c, edge)]
                for m in range(3):
                    link(grid, chain[m], chain[m+1], -sign, m == 0, m == 2)
        sign = grid.get((P-1, c), tile.BLANK)[E]
        if sign:
            x, y = P+c, 2*P+c
            chain = [(P-1, c), (x, c), (x, y), (-1-x, y), (-1-x, c), (-P, c)]
            for m in range(5):
                link(grid, chain[m], chain[m+1], -sign, m == 0, m == 4)
    assert all(-2*P <= x < 2*P and -P <= y < 3*P for x, y in grid)
    signs = inspect(grid, expected)
    total = sum(abs(sum(a)) for a in raw.values())
    assert signs[1] == signs[-1] == total
    assert all(max(abs(x), abs(y-3*P)) <= 3*P for x, y in expected if x >= 0)
    return total, sum(int(all(st)) for st in grid.values())


def mirrors():
    cnt = uniform = crossing = faces = 0
    for a in product(range(-2, 3), repeat=4):
        n, j = mirrored(1, 2, {(0, 0): a})
        cnt += 1
        uniform += bool(n)
        crossing += j
        faces += 2*n
    # Arbitrary boundary and internal signs, including mixed and zero controls.
    from random import Random
    rng = Random(87)
    for trial in range(64):
        a = {}
        for i, j in product(range(3), repeat=2):
            s = -a[i, j-1][N] if j else rng.randint(-2, 2)
            w = -a[i-1, j][E] if i else rng.randint(-2, 2)
            a[i, j] = s, rng.randint(-2, 2), rng.randint(-2, 2), w
        n, j = mirrored(3, 2, a)
        uniform += len({sum(x) > 0 for x in a.values() if sum(x)}) == 1
        cnt += 1
        crossing += j
        faces += 2*n
    print(cnt, "mirror controls,", uniform, "with one nonzero sign,",
          crossing, "crossings,", faces, "unpatched faces")


def planted():
    # r=2, on actual 36-by-36 boxes with repeated tile results cached.
    # Use tiny illustrative heights. The probability bound uses larger ones.
    r = 2
    B = 4
    D = 8*B
    R = 2*r*D
    count = pop = crossings = 0
    from random import Random
    rng = Random(67)
    for b, z, copies in product((0, 1), currents.sites(r), (1, 2, 5)):
        main = fresh()
        expected = {}
        for layer in range(copies):
            ht = {(x, y): rng.randint(0, 2) for x in range(1, 2*r) for y in range(1, r)}
            flow = currents.currents(r, b, z, layer == 0, ht)
            for i, j in product(range(2*r), range(r)):
                p = i, j
                inward = [flow.get(((i, j-1), p), 0), -flow.get((p, (i+1, j)), 0),
                          -flow.get((p, (i, j+1)), 0), flow.get(((i-1, j), p), 0)]
                if p == (r-1, 0) and layer == 0:
                    inward[S] = 1
                add(main, expected, block(B, i, j, inward), D*(i-r), 2+layer*R+D*j)
        # The top of the double inlet goes up column -1 to row 1.
        link(main, (-1, 0), (-1, 1), 1, omit_start=True)
        link(main, (-1, 1), (-D+1, 1), 1)
        link(main, (-D+1, 1), (-D+1, 2), 1, omit_end=True)
        out = []

        def inlet(x, y, d, sign):
            out.append((x, y, d, sign))

        inspect(main, expected, inlet)
        assert out == [(-1, 1, S, 1)]
        assert (2, 0) not in main
        patch = tile.ordinary(tile.S, tile.BLANK)
        patch[16, 16], patch[17, 17] = 0, 1
        assert tile.inspect(patch) == ((-1, 1), ())
        assert min(max(abs(x-2), y) for x, y in expected if x >= 0) <= R
        assert len(expected) == 1+2*copies
        assert all(((x >= 0) ^ (v < 0)) == b for (x, _), v in expected.items())
        assert sum(expected.values()) == 1
        count += 1
        pop += len(expected)+2
        crossings += sum(int(all(st)) for st in main.values())
    print(count, "planted controls,", crossings, "crossings,", pop, "full faces")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    tile.tile_check()
    print(local(), "local block configurations checked")
    mirrors()
    planted()
