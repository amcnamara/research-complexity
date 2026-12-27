"""Planar rotations from clipped faces, with an external face-walk check."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from random import Random
import sys

from cubes import bp, clock, cost, edge, eligible, one, unit

# CLOCK planar certificate at 1aa4544ace3aaf94fbc15da8aeb841f2c4290f4d.
src = Path(__file__).resolve().parents[1]/"logic-clock-planar"
assert sha256((src/"certificate.py").read_bytes()).hexdigest() == (
    "691884bdbdcd087ce289551b656715859e59834a32f09a6eb1d40083d336b674")
sys.path.insert(0, str(src))
from certificate import euler, faces


def clipped(width, height, mirror=False):
    # Slots in counterclockwise order. Keep the original slots even where an edge disappears.
    n = width*height
    slots = [dict() for _ in range(n)]
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    pair = []
    for a in (0, 1):
        step = [None]*n
        for x in range(-a, width, 2):
            for y in range(-a, height, 2):
                square = [(x, y), (x+1, y), (x+1, y+1), (x, y+1)]
                if bool(a) != mirror:
                    square.reverse()
                inside = []
                for i, (u, v) in enumerate(square):
                    if 0 <= u < width and 0 <= v < height:
                        j = u+width*v
                        inside.append(j)
                        for t, code in ((1, 2+a), (-1, 4+a)):
                            r, s = square[(i+t) % 4]
                            d = directions.index((r-u, s-v))
                            assert d not in slots[j]
                            slots[j][d] = code
                for u, v in zip(inside, inside[1:]+inside[:1]):
                    assert step[u] is None
                    step[u] = v
        assert sorted(step) == list(range(n))
        pair.append(step)
    orders = []
    for m in slots:
        cycle = [m[i] for i in range(4)]
        first = one({i for i in range(4) if cycle[i] < 4 <= cycle[i-1]})
        order = cycle[first:]+cycle[:first]
        assert set(order[:2]) == {2, 3} and set(order[2:]) == {4, 5}
        orders.append(order)
    bits, old = clock.encode(width, height)
    assert pair == [clock.inverse(p) if bool(i) != mirror else p for i, p in enumerate(old)]
    moves = clock.read(bits, pair)
    for i in range(n):
        v, u = divmod(i, width)
        assert moves[i] == (i-1 if u else None, i+1 if u+1 < width else None,
                            i-width if v else None, i+width if v+1 < height else None)
    return bits, pair, orders


@dataclass
class Layout:
    x: int
    y: int
    tips: dict
    units: dict
    votes: set


def make(width, height, q, labels, seed=431, mirror=False):
    bits, pair, orders = clipped(width, height, mirror)
    assert len(labels) == width*height and all(0 <= j < q for j in labels)
    g, cells, turns = [], [], {}
    for j, order in zip(labels, orders):
        x, y = len(g), len(g)+1
        g.extend((set(), set()))
        tips, units, first, votes = {}, {}, {}, {x}
        for s in [1, 2, 3, 4, 5, 6+j]:
            prev = x if s <= 3 else y
            for i in range(1, q+6):
                p, r, boxes = unit(g, 1+(s == i))
                units[s, i] = p, r, boxes
                votes.update(eligible(p, boxes))
                edge(g, prev, p)
                if i == 1:
                    first[s] = p
                prev = r
            tips[s] = prev
        edge(g, tips[1], tips[6+j])
        turns[x] = [first[t] for t in [1]+order[:2]]
        turns[y] = [first[t] for t in [6+j]+order[2:]]
        assert 2*len(votes) == cost(q)
        cells.append(Layout(x, y, tips, units, votes))
    for i, c in enumerate(cells):
        for j in range(2):
            edge(g, c.tips[2+j], cells[pair[j][i]].tips[4+j])
    assert bp.cubic(g) and bp.parts(g) is not None
    for c in cells:
        for p, r, boxes in c.units.values():
            z, w = boxes[0][0], boxes[-1][1]
            turns[p] = [one(g[p]-{r, z}), r, z]
            turns[r] = [p, one(g[r]-{p, w}), w]
            for box in boxes:
                for i, vertex in enumerate(box):
                    row = [box[i ^ bit] for bit in (1, 2, 4)]
                    if i < 2:
                        row[0] = one(g[vertex]-set(row[1:]))
                    turns[vertex] = row[::-1] if i.bit_count() % 2 else row

    ids = list(range(len(g)))
    Random(seed).shuffle(ids)
    graph, rot = [None]*len(g), [None]*len(g)
    for i, row in enumerate(g):
        graph[ids[i]] = {ids[j] for j in row}
        rot[ids[i]] = [ids[j] for j in turns[i]]
    plans = [Layout(ids[c.x], ids[c.y], {s: ids[y] for s, y in c.tips.items()},
                    {key: (ids[p], ids[r], [[ids[x] for x in b] for b in boxes])
                     for key, (p, r, boxes) in c.units.items()},
                    {ids[x] for x in c.votes}) for c in cells]
    assert len(graph) == cost(q)*width*height
    assert 2*euler(graph, rot) == len(graph)+4
    return graph, rot, plans


def tests():
    for n in range(1, 18):
        for h in range(1, 18):
            for m in (False, True):
                clipped(n, h, m)
    total = 0
    for n, h in ([(j, j) for j in range(1, 8)]+[(1, 4), (4, 1), (2, 3), (5, 4)]):
        for mirror in (True, False):
            g, rot, cells = make(n, h, 2, [i % 2 for i in range(n*h)], mirror=mirror)
            total += len(g)
            # A bad rotation is a bad certificate, even for a planar graph.
            rot[cells[0].x].reverse()
            assert 2*faces(g, rot) != len(g)+4
        print("rectangle", n, h, "vertices", len(g))
    print("clipped", 2*17**2, "full graphs", 22, "total vertices", total)


if __name__ == "__main__":
    tests()
