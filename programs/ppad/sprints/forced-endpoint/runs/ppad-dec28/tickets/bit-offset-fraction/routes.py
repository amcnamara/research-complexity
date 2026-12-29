"""Replay the stretch with independent segment and tile calculations."""

from itertools import product
from pathlib import Path
from random import Random
from subprocess import check_output
import sys
from types import ModuleType

ROOT = Path(__file__).resolve().parents[8]
PARENT = "d030919b801bcfaf2156fb84c785a5257fbc0c10"
TICKET = "programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/"


def pinned(name):
    src = check_output(["git", "show", PARENT + ":" + TICKET + name + ".py"], cwd=ROOT)
    mod = ModuleType(name)
    sys.modules[name] = mod
    exec(compile(src, name, "exec"), mod.__dict__)
    return mod


currents = pinned("currents")
tiles = pinned("tiles")
S, E, N, W = range(4)
A, L = 2, 2
U = 8*L*A
G = U-4*A


def coordinates(lo, hi, words):
    xs = [-1] + [i*A + words[2*i] for i in range(L+1)] + [G]
    ys = [lo] + [(1+i % 2)*A+words[2*i-1] for i in range(1, L+1)] + [hi]
    return xs, ys


def draw(grid, chain, sign):
    for i, (p, r) in enumerate(zip(chain, chain[1:])):
        tiles.link(grid, p, r, sign, i == 0, i+2 == len(chain))


def query(x, y, xs, ys, sign):
    # Evaluate only the matches and their neighboring coordinates.
    port = [0]*4
    for i, v in enumerate(ys):
        if y == v:
            if xs[i] <= x < xs[i+1]:
                port[E] = -sign
            if xs[i] < x <= xs[i+1]:
                port[W] = sign
    for i in range(1, L+2):
        if x == xs[i]:
            a, b = ys[i-1], ys[i]
            lo, hi = min(a, b), max(a, b)
            up = sign if b > a else -sign
            if lo <= y < hi:
                port[N] = -up
            if lo < y <= hi:
                port[S] = up
    return port


def corridors():
    tests = 0
    for row, end, *words in product(range(A), repeat=2*L+3):
        xs, ys = coordinates(row, end, words)
        for sign, vertical in product((-1, 1), (False, True)):
            def point(x, y):
                return (y, x) if vertical else (x, y)
            chain = [point(-1, row)]
            for i in range(1, L+2):
                chain += [point(xs[i], ys[i-1]), point(xs[i], ys[i])]
            chain.append(point(G, end))
            grid = tiles.fresh()
            draw(grid, chain, sign)
            for x, y in product(range(G), range(4*A)):
                p = query(x, y, xs, ys, sign)
                if vertical:
                    p = [p[W], p[N], p[E], p[S]]
                assert p == grid.get(point(x, y), [0]*4)
                tests += 1
    print(tests, "single-box queries along both axes")


def array(b, z, inlet, r, B):
    boxes, ends = tiles.fresh(), {}
    heights = {(x, y): 0 for x in range(1, 2*r) for y in range(1, r)}
    flow = currents.currents(r, b, z, inlet, heights)
    for p in product(range(2*r), range(r)):
        i, j = p
        inbound = [flow.get(((i, j-1), p), 0), -flow.get((p, (i+1, j)), 0),
                   -flow.get((p, (i, j+1)), 0), flow.get(((i-1, j), p), 0)]
        if inlet and p == (r-1, 0):
            inbound[S] += 1
        tiles.add(boxes, ends, tiles.block(B, i, j, inbound), 8*B*(i-r), 8*B*j)
    return boxes, ends


def place(grid, expected, boxes, ends, base, seed):
    rng = Random(seed)

    def square(x, y):
        return x*U+U//2, y*U+U//2+base
    positions = {}
    for p, state in sorted(boxes.items()):
        ox, oy = square(*p)
        h = ox+rng.randrange(A), oy+rng.randrange(A)
        positions[p] = h
        assert h not in grid
        grid[h] = state.copy()
        if p in ends:
            expected[h] = ends[p]
    for (x, y), state in sorted(boxes.items()):
        start = positions[x, y]
        for d in (E, N):
            if not state[d]:
                continue
            dx, dy = tiles.STEP[d]
            finish = positions[x+dx, y+dy]
            ox, oy = square(x, y)
            if d == N:
                ox, oy = oy, ox
            lo, hi = start[int(d == E)]-oy, finish[int(d == E)]-oy
            words = [rng.randrange(A) for _ in range(2*L+1)]
            xs, ys = coordinates(lo, hi, words)

            def point(a, b):
                u, v = ox+4*A+a, oy+b
                return (u, v) if d == E else (v, u)
            path = [start]
            for i in range(1, L+2):
                path += [point(xs[i], ys[i-1]), point(xs[i], ys[i])]
            draw(grid, path+[finish], -state[d])
    return positions


def planted():
    r, B = 2, 2
    D = 8*B
    R = 2*r*D*U
    controls = faces = cells = 0
    for b, z, copies in product((0, 1), currents.sites(r), (1, 2, 4)):
        grid, expected = tiles.fresh(), {}
        for i in range(copies):
            logical, ends = array(b, z, i == 0, r, B)
            pos = place(grid, expected, logical, ends, 2+i*R, 75+int(i == 0))
            if i == 0:
                inlet = pos[-D+1, 0]
                draw(grid, [(-1, 0), (-1, 1), (inlet[0], 1), inlet], 1)
        outside = []
        tiles.inspect(grid, expected, lambda *p: outside.append(p))
        assert outside == [(-1, 1, S, 1)]
        assert (2, 0) not in grid and len(expected) == 2*copies+1
        assert min(max(abs(x-2), y) for x, y in expected if x >= 0) <= R
        assert all(((x >= 0) ^ (value < 0)) == b for (x, _), value in expected.items())
        assert sum(expected.values()) == 1
        patch = tiles.tile.ordinary(36, tiles.tile.BLANK)
        patch[16, 16], patch[17, 17] = 0, 1
        assert tiles.tile.inspect(patch) == ((-1, 1), ())
        controls += 1
        faces += 2+len(expected)
        cells += len(grid)
    print(controls, "stretched controls,", cells, "used boxes,", faces, "full faces including pairs")


if __name__ == "__main__":
    tiles.tile.tile_check()
    corridors()
    planted()
