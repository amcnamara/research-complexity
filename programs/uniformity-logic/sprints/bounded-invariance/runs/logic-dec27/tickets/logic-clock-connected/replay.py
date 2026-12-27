"""Adverse graph tests for the connected clock. Run with python3 -B replay.py."""
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys

from pointed import voters

# Pinned generation and local fixtures at 65c92b2356fd6c203e4bb7815879cd642ee42c06.
source = Path(__file__).resolve().parent.parent / "logic-symmetry-degree"
for file, digest in {
    "ports": "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456",
    "histories": "0101548d6cf8c87897bacf53d8655075fc0edf848a66badc81b7bf948ed157a9",
    "integration": "a831af94888eb708508c0584886ffd778baad4046355c6133147ce682696f310",
    "squares": "5eba8ed90e0be63fccb9d8522f54795f8583b6a3dd794748b687a12993808b2c",
}.items():
    assert sha256((source / (file+".py")).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(source))
from integration import fixture, labels, positions, rule
from ports import make, size, reader


def union(gs):
    out = []
    for g in gs:
        n = len(out)
        out.extend({n + x for x in row} for row in g)
    return out


def catalogue(sides):
    # Remap tags and states so a single machine can stop initially
    # or use one of several disjoint chains from the same initial state.
    table, letters = {}, {}
    for w in sides:
        def state(s):
            return 0 if s == 0 else (w, s)
        for t, (a, b, instr) in fixture(w-1)[1].items():
            table[w, t] = state(a), None if b is None else state(b), instr
        letters[w] = [replace(x, data=((w, x.data[0]), *x.data[1:])) for x in labels(w)]
    return letters, rule(table)


stats = Counter()


def change(g, x, y, add):
    assert x != y and (x in g[y]) == (y in g[x]) == (not add)
    g[x] ^= {y}
    g[y] ^= {x}


def graph(xs, w, alphabet, seed=18):
    # Start with unjoined trees. Put both outgoing arms on the same hub.
    same = list(range(len(xs)))
    g, cells = make([alphabet.index(x) for x in xs], same, same, 10+len(alphabet), seed)
    for _, _, tip in cells:
        for i, j in ((4, 5), (7, 8)):
            change(g, tip[i], tip[j], False)
    for a, (_, _, tip) in enumerate(cells):
        j, i = divmod(a, w)
        if i+1 < w:
            change(g, tip[4], cells[a+1][2][7], True)
        if j+1 < w:
            change(g, tip[5], cells[a+w][2][8], True)
    return g, cells, {f for _, tail, _ in cells for f in tail}


def ball(g, x, radius):
    seen = layer = {x}
    for _ in range(radius):
        layer = {v for u in layer for v in g[u]} - seen
        if not layer:
            break
        seen = seen | layer
    return seen


def connected(g):
    return len(ball(g, 0, len(g))) == len(g)


def inspect(g, alphabet, check, single, balanced, expected=None):
    assert connected(g) == single
    assert all(len(row) <= 3 and x not in row and all(x in g[y] for y in row)
               for x, row in enumerate(g))
    actual = voters(g, alphabet, check)
    assert 2*len(actual) <= len(g)
    assert (2*len(actual) == len(g)) == balanced
    if expected is not None:
        assert actual == expected
    stats["graphs"] += 1
    stats["starts"] += len(g)
    stats["balanced"] += balanced
    stats["connected balanced"] += balanced and single
    return len(g)-2*len(actual)


def positive():
    letters, check = catalogue((1, 2, 3))
    alphabet = list(dict.fromkeys(x for xs in letters.values() for x in xs))
    c = size(10+len(alphabet))
    for w, xs in letters.items():
        g, _, expected = graph(xs, w, alphabet, 73+w)
        assert len(g) == 2*c*w*w
        inspect(g, alphabet, check, True, True, expected)
        if w == 1:
            assert sum(map(len, g)) == 2*(len(g)-1)
            assert not voters(g, alphabet, check, discard_free=True)
    print("common table, letters, half per cell", len(alphabet), c, flush=True)


def projected(g, lift, x, radius):
    base, lifted = ball(g, x, radius), ball(lift, x, radius)
    n = len(g)
    return (len(base) == len(lifted) and base == {y % n for y in lifted}
            and all(g[y % n] & base == {z % n for z in lift[y] & lifted}
                    for y in lifted))


def crossed(g, edges):
    n = len(g)
    h = union([g, g])
    for a, b in edges:
        for i in (0, n):
            change(h, a+i, b+i, False)
            change(h, a+i, b+n-i, True)
    return h


def seams():
    xs = labels(2)
    check = rule(fixture(1)[1])
    g, cells, expected = graph(xs, 2, xs)
    n = len(g)
    twice = expected | {x+n for x in expected}
    tips = [t for _, _, t in cells]
    inspect(g, xs, check, True, True, expected)
    inspect(union([g, g]), xs, check, False, True, twice)
    bridge = (cells[0][0], cells[0][1][0])
    inspect(crossed(g, [bridge]), xs, check, False, True, twice)
    sides = [(tips[i][4], tips[i+1][7]) for i in (0, 2)]
    inspect(crossed(g, sides), xs, check, False, True, twice)
    lift = crossed(g, sides[:1])
    loss = inspect(lift, xs, check, True, False)
    r = 4*(2*(10+len(xs))+1)
    x = sides[0][0]
    assert projected(g, lift, x, r-1) and not projected(g, lift, x, r)
    print("cycle switch, first bad radius on cycle, deficit", r, loss, flush=True)
    for how in ("one bridge", "all rows", "wrapped rows", "tip to tail"):
        h = union([g, g])
        if how == "tip to tail":
            change(h, tips[1][4], n+cells[0][1][-1], True)
        else:
            for i in ([0] if how == "one bridge" else [0, 2]):
                change(h, tips[i+1][4], n+tips[i][7], True)
                if how == "wrapped rows":
                    change(h, n+tips[i+1][4], tips[i][7], True)
        print(how, "deficit", inspect(h, xs, check, True, False), flush=True)

    # Control. The total-permutation rule admits the joined pair across cuts.
    h, v = positions(2)
    h, v = h+[x+4 for x in h], v+[x+4 for x in v]
    for i in (1, 3):
        h[i], h[i+4] = h[i+4], h[i]
    old, blocks = make(list(range(4))*2, h, v, 10+len(xs))
    read, _ = reader(old, 10+len(xs), lambda *cs: check(*(xs[i] for i in cs)))
    assert connected(old)
    assert {f for f in range(len(old)) if read(f) is not None} == {
        f for _, tail, _ in blocks for f in tail}
    print("total permutation control, connected and balanced", len(old), flush=True)


def faults():
    xs = labels(2)
    check = rule(fixture(1)[1])
    x = xs[0]
    changes = [replace(x, sign=1), replace(x, x=False), replace(x, y=False),
               replace(x, digit=(*x.digit[:-1], 2)), replace(x, data=(0, 1, 0, 1, 1))]
    alphabet = xs + changes
    for i, change_at_zero in enumerate(changes):
        g, _, _ = graph([change_at_zero, *xs[1:]], 2, alphabet, i)
        inspect(g, alphabet, check, True, False)


if __name__ == "__main__":
    positive()
    seams()
    faults()
    print(dict(stats))
