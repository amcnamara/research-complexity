"""Contrast a print with data-dependent wiring and a length-only template."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bit-fixed-depth"))
from wider import Wider, Layout, tiles
from layout import description
from check_layout import row, value, routed
from check_print import template, verify
from controls import const


class Specific(Wider):
    """Use the original tile layout with dyadic arithmetic and direct pins."""
    def __init__(self, m, rows):
        Layout.__init__(self, m, 2, direct=rows)


def serialize(net):
    assert net.n == 0
    costs = net.costs()
    header, body = template(net)
    assert len(header+body) == costs["bits"]
    verify(net, [], header+body)
    assert costs["depth"] <= 40
    return costs


def check():
    count = 0
    c0, c1, last = const(0), const(1), row((2,), int)
    mixed = [last, c1, last, c0, c0, last]
    balanced = [last, c1, last, last, c0, last]
    examples = [
        ([c1, c0, c0, c0, c0, c0], {4: 1}),
        (mixed, {2: 1, 1: -1, 7: 1}),
        ([c0, c1, c0, c0, c0, c0], {2: 1}),
        (balanced, {2: 1, 5: -1, 7: 1})]
    for rows, expected in examples:
        net = Specific(3, rows)
        serialize(net)
        s, p = [[value(block, 3, v) for v in range(8)] for block in (rows[:3], rows[3:])]
        assert tiles.check_graph(s, p) == expected
        right = sum(sign for v, sign in expected.items() if v >= 4)
        assert right == (rows == mixed or rows == examples[0][0])
        grid = tiles.check_mesh(s, p)
        points = [(x, y) for y in range(513) for x in range(513-y)]
        assert net.batch(points, []) == [grid.get(pt, 0) for pt in points]
        count += len(points)
    print("specialized grid checks", count)
    sparse = 0
    for m in (5, 9, 17, 33):
        limit, a, size = 64 << m, 24 << m, 1 << m
        compiled = []
        for shift in (0, 1):
            rows = routed(m, shift)
            fixed, net = Layout(m, 2), Specific(m, rows)
            cost = serialize(net)
            compiled.append(net.gates)
            pts = [(0, 0), (a+7, 0), (a+8, 0), (0, limit), (limit, 0)]
            for i, j in product([0, 1, size//2-1, size//2, size-1], repeat=2):
                pts.extend((a+16*i+x, 1+16*j+y)
                           for x, y in product((0, 7, 8, 15, 16), repeat=2))
            assert net.batch(pts, []) == fixed.batch(pts, description(m, 2, rows))
            sparse += len(pts)
        assert compiled[0] != compiled[1]
        print("specialized m", m, "shift 1", cost)
    print("sparse label comparisons", sparse)


if __name__ == "__main__":
    check()
