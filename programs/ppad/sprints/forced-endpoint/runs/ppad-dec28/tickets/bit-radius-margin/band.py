"""Finite incidence and distance checks for the band. Run from the root."""

from collections import Counter
from itertools import product
from math import isqrt
from subprocess import check_output
from types import ModuleType


def pinned_layout():
    commit = "84410d92d6aa57ff6c74a4feb996102fef47bfd8"
    name = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
            "tickets/bit-box-margin/copies.py")
    lib = ModuleType("copy_audit")
    exec(compile(check_output(["git", "show", commit+":"+name]), name, "exec"),
         lib.__dict__)
    return lib, lib.layout_module()


def inspect_band(tile):
    # The closed two-box strip at a given height. Inspect each physical
    # triangle including along the seam, and both directed perimeters.
    s = tile.S
    assert s == 36
    profiles = {}
    for kind in (None, 0, 1, "pair"):
        strip = dict.fromkeys(product(range(2*s+1), range(s+1)), 2)
        if kind == "pair":
            strip[s+16, 16], strip[s+17, 17] = 0, 1
            assert (strip[s+16, 16], strip[s+17, 16], strip[s+17, 17]) == (0, 2, 1)
        elif kind is not None:
            strip[s, 17], strip[s, 18] = kind, 1-kind
        assert all(strip[pos] == 2 for pos in tile.rim(0, 0, 2*s, s))
        (left, lp), (right, rp) = (tile.inspect(strip, u) for u in (0, s))
        if kind in (0, 1):
            d = 2*kind-1
            assert (left, right) == ((-d,), (d,))
            # Up from offset 17 in the left box, down from 18 in the right.
            assert lp == ((s+17, -d),) and rp == ((3*s+18, d),)
        else:
            assert not (lp or rp or left)
            assert right == ((-1, 1) if kind == "pair" else ())
        profiles[kind] = left, right
    return profiles


def patterns():
    for m in range(3):
        for mask in range(1, 1 << (1 << m)):
            yield m, mask
    # In the smaller layout the last word lands in the top box row.
    for mask in (1, 1 << 15, 0xffff, 0x5aa0):
        yield 4, mask


def audit(layout, tile):
    halves = tile.tile_check()
    profiles = inspect_band(tile)
    count = population = far = last = crosses = 0
    for base in tile.possibilities():
        pred = {v: u for u, v in base.items()}
        ends = (base.keys() ^ pred.keys())-{0}
        s = [base.get(x, x) for x in range(4)]
        p = [pred.get(x, x) for x in range(4)]
        for bit, h in product((0, 1), (2, 3)):
            graph = layout.lift(s, p, h)
            back = {v: u for u, v in graph.items()}
            labels = tuple(bit if v in ends else v % 2 for v in range(4))*(1 << h)
            V, J = len(labels), (1 << h)-1
            t = 2*V+2
            crossings, common, E0 = tile.verify(graph, labels, halves)
            crosses += crossings
            assert common and E0 == J*len(ends)
            for y in range(V+1, t):
                for x in (t-1, t):
                    assert tile.local_state(x, y, graph, back, labels) == tile.BLANK
            initial = {}
            for x in range(2*t):
                if x not in (t-1, t):
                    faces, _ = tile.tile(tile.local_state(x, 0, graph, back, labels))
                    if faces:
                        initial[x, 0] = faces
            assert len(initial) == E0
            for m, mask in patterns():
                M = 1 << m
                ceiling = isqrt(m - 1) + 1 if m else 0
                assert M <= V and (1 << ceiling) <= t.bit_length()-1
                occ = dict(initial)
                for row in range(V+1, t):
                    j = row-(V+2)
                    if row == V+1:
                        kind = "pair"
                    elif 0 <= j < M and mask >> j & 1:
                        kind = bit
                    else:
                        kind = None
                    for half, faces in enumerate(profiles[kind]):
                        if faces:
                            occ[t-1+half, row] = faces
                charged = {pos: sum(faces) for pos, faces in occ.items() if sum(faces)}
                assert occ.keys()-charged.keys() == {(t, V+1)}
                assert all(((x >= t) ^ (d < 0)) == bit for (x, _), d in charged.items())
                distance = min(max(abs(x-t), abs(y-(V+1))) for x, y in charged if x >= t)
                assert distance == (mask & -mask).bit_length() <= M
                far += int(distance == M)
                last += int((t, t-1) in charged)
                votes = Counter((x >= t) ^ (v < 0)
                                for (x, _), faces in occ.items() for v in faces)
                A = E0 + 2*mask.bit_count()
                assert votes[bit] == A+1 and votes[1-bit] == 1 and votes.total() == A+2
                d = sum(v for (x, _), v in charged.items() if x >= t)
                assert sum(charged.values()) == 1 and 2*d-1 == (2*bit-1)*A
                count += 1
                population += votes.total()
    print(count, "overlays,", population, "full faces,", far, "tight radii,",
          last, "occupied top rows,", crosses, "crossings before overlays")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    audit(*pinned_layout())
