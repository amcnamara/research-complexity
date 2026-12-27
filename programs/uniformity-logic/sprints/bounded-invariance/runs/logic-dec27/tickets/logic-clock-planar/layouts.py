"""Draw the pinned CLOCK witnesses and rerun their first-point tests."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

from certificate import adverse, euler, faces, straight


def load(ticket, hashes):
    folder = Path(__file__).resolve().parents[1] / ("logic-clock-" + ticket)
    for f, pin in hashes.items():
        assert sha256((folder / (f+".py")).read_bytes()).hexdigest() == pin
    sys.path.insert(0, str(folder))
    spec = spec_from_file_location("examples_" + ticket, folder / "replay.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


free = load("connected", {
    "replay": "47a6e124d88227b2d993c1b5e1843c25632cd48abcca7b5b222d4e4bfb63b3ac",
    "pointed": "280cd53f8ee8c4e91d091930c23681fb38aea4055f764a2446b44900f76e8160",
})
full = load("cubic", {
    "replay": "376ab05a7eb39a0333fa2a78dc9aa4225e8bb97f8430f457c25c969e51b0181f",
    "blocks": "5671d83eb7043e4c268d8599b525cd1aa0e927dd2a377760c81f6fe47c6d8bd5",
})
from blocks import inverse


def coordinates(g, cells, k, width):
    length = 2*k+1
    d = 10*length
    step = 6*d+10
    xy = [None]*len(g)
    tips = {v for _, _, ports in cells for v in ports.values()}

    for i, (root, tail, ports) in enumerate(cells):
        y0, x0 = divmod(i, width)

        def mark(v, x, y):
            assert abs(x) <= 3*d and abs(y) <= 3*d
            p = step*x0+x, step*y0+y
            assert xy[v] in (None, p)
            xy[v] = p

        mark(root, 0, 0)
        assert len(tail) == free.size(k)
        for j, u in enumerate(tail, 1):
            mark(u, -j, j)
        for code, tip in ports.items():
            # Walk from the tip inward. At each step discard the previous
            # vertex, any joined tip, and a possible coded side leaf.
            last, u = None, tip
            for j in range(k, 0, -1):
                if code in (4, 5, 7, 8):
                    a = 10*(2*j if j < k else length)
                    x, y = d+2*a, d-a
                    if code in (5, 8):
                        x, y = y, x
                    if code in (7, 8):
                        x, y = -x, -y
                else:
                    a = length-j if code in (3, 6) else j
                    x = y = (10 if code in (2, 3) else -10)*a
                mark(u, x, y)
                rest = g[u] - {last} - tips
                leaves = {v for v in rest if g[v] == {u}}
                assert len(leaves) == int(j == code)
                for v in leaves:
                    mark(v, x+1, y)
                v, = rest - leaves
                last, u = u, v
            a = d if code in (3, 4, 5) else -d if code in (6, 7, 8) else 0
            mark(u, a, a)
    return xy


def free_test():
    cases, check = free.catalogue((1, 2, 3))
    alphabet = list(dict.fromkeys(x for row in cases.values() for x in row))
    k = 10+len(alphabet)
    for s, letters in cases.items():
        g, cells, planned = free.graph(letters, s, alphabet, seed=90+s)
        assert len(g) == 2*free.size(k)*s*s
        assert sum(map(len, g)) == 2*(len(g)-s*s+2*s*(s-1))
        xy = coordinates(g, cells, k, s)
        f = straight(g, xy)
        assert f == 1+(s-1)**2
        for _, _, tips in cells:
            for code in (4, 5, 7, 8):
                v = tips[code]
                assert any(sum(abs(a-b) for a, b in zip(xy[u], xy[v])) == 10
                           for u in g[v]) == (len(g[v]) == 2)
        votes = free.voters(g, alphabet, check)
        assert votes == planned and 2*len(votes) == len(g)
        print("free side, vertices, faces, votes", s, len(g), f, len(votes), flush=True)


def rotations(g, cells, pair, w):
    turns = list(map(sorted, g))
    opposite = list(map(inverse, pair))

    def diamond(block):
        a, b, c, d = block
        before, = g[a] - {b, c}
        after, = g[d] - {b, c}
        turns[a] = [before, c, b]
        turns[b] = [a, c, d]
        turns[c] = [a, d, b]
        turns[d] = [after, b, c]

    def side(i, j):
        return [(1, 0), (0, 1), (-1, 0), (0, -1)].index((j % w-i % w, j//w-i//w))

    doubles = []
    for i, cell in enumerate(cells):
        for arm in [cell.tail, *cell.arms.values()]:
            for block in arm:
                diamond(block)
        for cap in cell.caps.values():
            diamond(cap[-4:])
        for k, code in enumerate((2, 5)):
            a, b, c, _ = cell.arms[code][0]
            hub, = g[a] - {b, c}
            out, inc = (cell.arms[j][0][0] for j in (code+1, code+2))
            j, h = pair[k][i], opposite[k][i]
            if j == h:
                if i != j:
                    doubles.append(hub)
            else:
                delta = (side(i, h)-side(i, j)) % 4
                assert delta in (1, 3)
                if delta == 3:
                    out, inc = inc, out
            turns[hub] = [a, out, inc]
    return turns, doubles


def cubic_test():
    cases, check = full.table_for((1, 2, 3))
    alphabet = list(dict.fromkeys(x for row in cases.values() for x in row))
    q = len(alphabet)
    for s, letters in cases.items():
        _, pair = full.encode(s, s)
        for reverse in (False, True):
            if reverse:
                pair = [inverse(pair[0]), pair[1]]
            g, cells = full.make([alphabet.index(x) for x in letters], *pair,
                                 q, seed=102+2*s+reverse)
            assert full.cubic(g) and len(g) == full.cost(q)*s*s
            turns, doubles = rotations(g, cells, pair, s)
            f = euler(g, turns)
            assert f == len(g)//2+2
            planned = {v: c.root for c in cells for v in c.votes}
            votes = full.voters(g, alphabet, check)
            assert votes == planned and 2*len(votes) == len(g)
            print("cubic side, reverse, vertices, faces, votes, doubled edges",
                  s, reverse, len(g), f, len(votes), len(doubles)//2, flush=True)

    # More rectangles and both orientations, as drawing tests only.
    tested = spoilt = flexible = 0
    for w in range(1, 6):
        for h in range(1, 6):
            _, base = full.encode(w, h)
            for mask in range(4):
                pair = [inverse(p) if mask >> k & 1 else p for k, p in enumerate(base)]
                g, cells = full.make([(i % 2) for i in range(w*h)], *pair, 2, seed=tested)
                turns, doubles = rotations(g, cells, pair, w)
                f = euler(g, turns)
                assert f == len(g)//2+2
                tested += 1
                if doubles:
                    v = doubles[0]
                    turns[v].reverse()
                    # On a path the doubled join separates two pieces.
                    # On a genuine rectangle it lies beside a second route.
                    if min(w, h) == 1:
                        assert faces(g, turns) == f
                        flexible += 1
                    else:
                        assert faces(g, turns) == f-2
                        spoilt += 1
    print("drawing tests, spoiled rotations, flexible flips", tested, spoilt, flexible)


if __name__ == "__main__":
    adverse()
    free_test()
    cubic_test()
