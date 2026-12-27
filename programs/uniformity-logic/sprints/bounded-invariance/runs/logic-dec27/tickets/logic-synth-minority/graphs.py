"""Finite controls for prefix.md and grid.md. Use a stationary accepting head."""

from collections import defaultdict
from itertools import product
from random import Random

D = 8
C = 2 ** (D - 1)
G = 1 + D + 6
L = G + 3
LENGTHS = range(3, L + 2)
SLOTS = sum(LENGTHS) + 1
FILL = 2 * C - 1 - SLOTS
NONZERO = ("D1", "D2", "D3")
COPIES = NONZERO + ("S", "H", "V") + tuple(range(C - 8))
WORDS = ("A", "B") + COPIES
TILED = ("A", "S", "H", "V")
TILES = tuple(product((-1, 0, 1), (0, 1), (-1, 0, 1)))
CODES = [("I", a) for a in "XY"] + [("M", None), ("R", None)]
CODES += [("pad", i) for i in range(FILL)]
CODES += [(r, t) for r in WORDS for t in (TILES if r in TILED else (None,))]
assert len(set(CODES)) == len(CODES) <= 2 ** (G - 1)
assert len(WORDS) == C and D <= SLOTS <= 2 * C - 1 and 2 * len(TILES) + 4 <= 64


def tile(x, width):
    return (-1 if not x else int(x == 1), int(x == 0), -1 if x == width - 1 else 0)


def build(m):
    # Records are used to construct and damage fixtures, never to evaluate a start.
    edges = defaultdict(set)

    def link(a, b):
        assert a != b
        edges[a].add(b)
        edges[b].add(a)

    for length in LENGTHS:
        v = "center"
        for step in range(1, length + 1):
            w = (length, step)
            link(v, w)
            v = w

    def data(v, code):
        k = CODES.index(code)
        link(v, (3, 1))
        for bit in range(G - 1):
            if k >> bit & 1:
                link(v, (bit + 4, 1))

    for h in range(FILL):
        data(("pad", h), ("pad", h))
    for j in range(1, m + 1):
        data(("I", j), ("I", "XY"[(j - 1) % 2]))
        data(("M", j), ("M", None))
        link(("I", j), ("M", j))
        data(("R", j), ("R", None))
        for i in range(1, j + 1):
            link(("I", j), ("R", i))

    width = 2 ** ((m + 1) // 2)
    for j in range(1, m + 1):
        for w in range(2**j):
            x = sum(((w >> h) & 1) << (h // 2) for h in range(0, m, 2))
            for role in WORDS:
                if role in NONZERO and not w:
                    continue
                p = (role, j, w)
                data(p, (role, tile(x, width) if role in TILED else None))
                link(p, ("M", j))
                for h in range(j):
                    if w >> h & 1:
                        link(p, ("I", h + 1))
                if role == "B":
                    for h in range(1, j + 1):
                        link(p, ("A", h, w % (2**h)))
                elif role in COPIES:
                    link(p, ("A", j, w))
            if j == m:
                for start, target in enumerate(("H", "V")):
                    z = w
                    for h in range(start, m, 2):
                        z ^= 1 << h
                        if z >> h & 1:
                            link(("S", m, w), (target, m, z))
                            break

    keys = list(edges)
    Random(1701 + m).shuffle(keys)
    lab = {v: i for i, v in enumerate(keys, 1)}
    graph = {lab[v]: {lab[y] for y in nbrs} for v, nbrs in edges.items()}
    assert len(graph) == 2 ** (D + m) - 1
    return graph, lab


def one(s):
    assert len(s) == 1
    return next(iter(s))


def layers(graph, root):
    hit = {root}
    shells = [{root}]
    while fringe := {y for x in shells[-1] for y in graph[x] if y not in hit}:
        hit |= fringe
        shells.append(fringe)
    assert len(hit) == len(graph) and len(shells) <= 2 * L + 2
    return shells


def parse(graph, first):
    far = one(layers(graph, first)[-1])
    guides = layers(graph, far)
    c = one(guides[L + 1] if len(guides[L + 1]) == 1 else guides[L])
    shells = layers(graph, c)
    assert len(shells) == L + 2
    shells.append(set())
    fixed = {c}
    steps = []
    for length in LENGTHS:
        v = one({x for x in shells[length] if not graph[x] & shells[length + 1]})
        last = set()
        for h in range(length, 0, -1):
            assert v not in fixed
            fixed.add(v)
            parent = one(graph[v] & shells[h - 1])
            if h == 1:
                steps.append(v)
                assert parent == c
            else:
                assert graph[v] == {parent} | last
            last = {v}
            v = parent
    assert len(fixed) == SLOTS and graph[c] == set(steps)
    data = graph.keys() - fixed
    assert data <= shells[2]
    for i, p in enumerate(steps):
        assert len(graph[p] & fixed) == 2
        assert i < G or not graph[p] & data
    roles = defaultdict(set)
    tags = {}
    for v in data:
        assert steps[0] in graph[v]
        k = sum(1 << h for h, p in enumerate(steps[1:G]) if p in graph[v])
        role, tag = CODES[k]
        roles[role].add(v)
        tags[v] = tag
    assert roles["I"] and len(roles["pad"]) == FILL
    assert {tags[v] for v in roles["pad"]} == set(range(FILL))
    return roles, tags, tuple(steps[:D])


def passes(graph, roles, tags, i, grid):
    rows, markers, cols = (roles[r] for r in ("I", "M", "R"))
    words = set().union(*(roles[r] for r in WORDS))
    p = {z: graph[z] & cols for z in rows}
    earlier = {z for z in rows if p[z] < p[i]}
    later = {z for z in rows if p[i] < p[z]}
    if not p[i] or earlier | later | {i} != rows or len(graph[i] & markers) != 1:
        return False
    u = one(graph[i] & markers)
    at = graph[u] & words
    if graph[u] & rows != {i} or any(graph[v] & markers != {u} for v in at):
        return False

    def levels(zs):
        ms = {y for z in zs for y in graph[z] & markers}
        return {x for y in ms for x in graph[y] & words}

    def bit(v):
        return v in graph[i]

    below = levels(earlier)
    above = levels(later | {i})
    aa, bb = roles["A"], roles["B"]
    here_a, here_b = at & aa, at & bb
    if {bit(v) for v in here_b} != {0, 1}:
        return False
    for a in below & aa:
        if {bit(v) for v in here_b & graph[a]} != {0, 1}:
            return False
    if any(not graph[v] & here_a for v in here_b):
        return False
    copy = words - aa - bb
    for a in aa:
        if a in above and any(bit(v) != bit(a) for v in graph[a] & bb):
            return False
        if any(bit(v) != bit(a) for v in graph[a] & copy):
            return False
        if any(tags[v] != tags[a] for role in ("S", "H", "V") for v in graph[a] & roles[role]):
            return False
        if a in here_a:
            for role in COPIES:
                if role not in NONZERO or graph[a] & rows:
                    if not graph[a] & at & roles[role]:
                        return False
    if not grid:
        return True
    if (not earlier and tags[i] != "X") or (not later and tags[i] != "Y"):
        return False
    if any(tags[i] == tags[z] and all(p[z] <= p[y] for y in later) for z in later):
        return False
    xs, ys = ({z for z in rows if tags[z] == axis} for axis in "XY")
    for v in roles["S"]:
        for role, axis in (("H", xs), ("V", ys)):
            nbrs = graph[v] & roles[role]
            flip = i in axis and earlier & axis <= graph[v]
            if any(bit(w) != (bit(v) ^ flip) for w in nbrs):
                return False
            if not later and v in at:
                if bool(nbrs & at) == (axis <= graph[v]):
                    return False
                for w in nbrs & at:
                    if role == "H" and tags[v][1:] != tags[w][:2]:
                        return False
                    if role == "V" and tags[v][1] != tags[w][1]:
                        return False
        if not later and v in at:
            left, center, right = tags[v]
            if (left == -1) != (not graph[v] & xs) or (right == -1) != (xs <= graph[v]):
                return False
            if not graph[v] & ys and center != int(not graph[v] & xs):
                return False
    return True


def count(graph, first, grid=True):
    roles, tags, bonus = parse(graph, first)
    b = len(bonus) + sum(passes(graph, roles, tags, i, grid) for i in roles["I"])
    return b, min(b, len(graph) - b) >= len(graph).bit_length()


def controls():
    for m in (1, 2, 3, 4, 6):
        graph, lab = build(m)
        i = lab["I", 1]
        expected = parse(graph, i)
        starts = ["center", ("R", 1), ("A", m, 0), ("S", m, 1),
                  (L + 1, 1), (L + 1, L + 1), (L, L), (3, 3)]
        starts += [("I", j) for j in range(1, m + 1)]
        for f in starts:
            assert parse(graph, lab[f]) == expected
        assert count(graph, i, False) == (D + m, True)
        b, ok = count(graph, i)
        assert ok == (m % 2 == 0)
        print("levels", m, "vertices", len(graph), "grid starts", b, "qualifies", ok)
    graph, lab = build(4)
    i = lab["I", 1]
    # A jump over two levels has four witnesses for the requested last bit.
    a = lab["A", 1, 0]
    targets = [lab["B", 4, z] for z in (8, 10, 12, 14)]
    for k, b in enumerate(targets, 1):
        graph[a].remove(b)
        graph[b].remove(a)
        assert count(graph, i)[1] == (k < len(targets))
    for b in targets:
        graph[a].add(b)
        graph[b].add(a)
    print("nonconsecutive extension survives 3 deletions, fails on fourth")
    edits = [
        (("A", 3, 0), ("B", 4, 8)),     # last available extension lost
        (("A", 2, 1), ("B", 2, 1)),     # missing same-level copy
        (("A", 1, 1), ("D1", 1, 1)),    # unpaid nonzero word
        (("A", 2, 2), ("M", 1)),        # two levels
        (("I", 2), ("M", 3)),           # shared private marker
        (("I", 2), ("R", 2)),           # duplicate order row
        (("A", 2, 0), ("B", 4, 3)),     # different prefix
        (("I", 3), ("V", 4, 7)),        # unequal tile-copy address
        (("S", 4, 0), ("H", 4, 1)),     # missing next
        (("S", 4, 1), ("H", 4, 0)),     # missed high-bit carry
        (("S", 4, 10), ("V", 4, 0)),    # wraparound
    ]
    for a, b in edits:
        x, y = lab[a], lab[b]
        graph[x] ^= {y}
        graph[y] ^= {x}
        assert not count(graph, i)[1], (a, b)
        graph[x] ^= {y}
        graph[y] ^= {x}
    # An extra copy of an all-zero word can preserve every selector check.
    extra = len(graph) + 1
    graph[extra] = graph[lab["A", 4, 0]].copy()
    for v in graph[extra]:
        graph[v].add(extra)
    assert count(graph, i) == (D + 4, False)
    print("rejected", len(edits), "edge edits and one surplus vertex with all selectors good")


if __name__ == "__main__":
    controls()
