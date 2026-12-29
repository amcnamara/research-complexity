"""Check actual proposal overrides and the resulting oriented box layouts.

Run from the root. The local tile and rank-matching checks use the published
bit-succinct-seam replay at the exact revision used in the proof.
"""

from collections import Counter
from itertools import product
from subprocess import check_output
from types import ModuleType


def layout_module():
    pin = "c0b6412568df691ae070706fa38f1510439fa803"
    name = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
            "tickets/bit-succinct-seam/routing.py")
    code = check_output(["git", "show", pin+":"+name])
    lib = ModuleType("published_tiles")
    exec(compile(code, name, "exec"), lib.__dict__)
    return lib


def edges(s, p):
    return {v: w for v, w in enumerate(s) if p[w] == v}


def lift(s, p, h):
    # Every raw proposal is used, including those failing mutuality.
    w = len(s)
    J = (1 << h)-1
    S, P = [], []
    for j in range(J+1):
        for x in range(w):
            if j == J:
                S.append(j*w+x)
                P.append(j*w+x)
            elif j % 2:
                S.append(j*w+p[x] if x else (j+1)*w)
                P.append(j*w+s[x])
            else:
                S.append(j*w+s[x])
                P.append(j*w+p[x] if x or not j else (j-1)*w)
    assert S[0] != 0 and P[0] == P[S[0]] == 0
    lifted = edges(S, P)
    original = edges(s, p)
    target = {J*w+x: J*w+x for x in range(w)}
    for j in range(J):
        for x, y in original.items():
            a, b = (x, y) if j % 2 == 0 else (y, x)
            target[j*w+a] = j*w+b
        if j % 2:
            target[j*w] = (j+1)*w
    assert lifted == target
    return lifted


def proposals():
    cases = 0
    for s in product(range(4), repeat=4):
        if not s[0]:
            continue
        for tail in product(range(4), repeat=3):
            p = (0,)+tail
            if p[s[0]] != 0:
                continue
            for h in (2, 3, 5):
                lift(s, p, h)
            cases += 1
    print("All", cases, "valid raw proposal pairs on four vertices checked at three tag widths")


def boards():
    tile = layout_module()
    halves = tile.tile_check()
    blank = tile.ordinary(tile.S, tile.BLANK)
    blank[16, 16], blank[17, 17] = 0, 1
    assert tile.inspect(blank) == ((-1, 1), ())
    layouts, total_crossings, public_faces = 0, 0, 0
    for graph in tile.possibilities():
        pred = {b: a for a, b in graph.items()}
        s = [graph.get(x, x) for x in range(4)]
        p = [pred.get(x, x) for x in range(4)]
        endpoints = (set(graph) ^ set(pred))-{0}
        for bit in (0, 1):
            # Alternate arbitrary labels on internal vertices.
            labels = tuple(bit if v in endpoints else v % 2 for v in range(4))
            for h in (2, 3):
                copied = lift(s, p, h)
                backward = {y: x for x, y in copied.items()}
                colors = labels*(1 << h)
                t = 2*len(colors)+2
                crossings, common, count = tile.verify(copied, colors, halves)
                assert common and count == ((1 << h)-1)*len(endpoints)
                assert tile.local_state(t+2, 0, copied, backward, colors) == tile.BLANK
                # Count every charged bottom tile then insert the audited neutral tile.
                votes = Counter({0: 1, 1: 1})
                right = []
                for x in range(2*t):
                    if x in (t-1, t, t+2):
                        continue
                    state = tile.local_state(x, 0, copied, backward, colors)
                    for sign in tile.tile(state)[0]:
                        vote = (x >= t) ^ (sign < 0)
                        assert vote == bit
                        votes[vote] += 1
                        if x >= t:
                            right.append(x-t-2)
                assert 0 < min(right) < 4*len(labels)
                assert votes[bit] == count+1 and votes[1-bit] == 1
                assert votes.total() == count+2
                total_crossings += crossings
                layouts += 1
                public_faces += votes.total()
    print(layouts, "layouts with a public pair,", total_crossings,
          "crossings and", public_faces, "full faces")


if __name__ == "__main__":
    proposals()
    boards()
