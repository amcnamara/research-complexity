"""Labelled fixtures for price.md and history.md. Python 3.10 or later.

The parser and build pattern adapt logic-synth-minority/graphs.py at
f38bdbf0abce50027f38075eff4eb6259878de41. Here both prefix orders,
private next markers, code slots, charges, tile rules and replicas are used.
"""
from collections import defaultdict
from itertools import product
from random import Random

D, C, M = 9, 3, 7
G = 1 + D + 11
L = G + 3
LENGTHS = range(3, L + 2)
SLOTS = sum(LENGTHS) + 1
SCALE = (128, 64)
FILL = 2 * sum(SCALE) - 1 - SLOTS
N = 3 * 2**(D + M - 2) - 1
T = 2**C
CYCLE = ("X0", "X1", "X2", "Y0", "Y1", "Y2", "Z")
DISCOUNT = ("D1", "D2", "D3")
TILED = ("A", "S", "H", "V")
FWD = TILED + ("B",) + DISCOUNT + tuple(range(SCALE[0] - 8))
REV = ("a", "b") + tuple(range(128, 128 + SCALE[1] - 2))
FAMILIES = (("A", "B", FWD), ("a", "b", REV))
WORDS = FWD + REV + ("P",)

# A deterministic finite control accepts just when it reads a third stroke.
# Letters are unchanged. States 3 and 4 are stationary accept and reject.
CELLS = list(product("s#_", (None, 0, 1, 2, 3, 4)))
TILES = [t for t in product(CELLS+[None], CELLS, CELLS+[None])
         if sum(s is not None and s[1] is not None for s in t) <= 1]
CODES = [("I", (t, b)) for t in CYCLE for b in range(1 + (t == "X0"))]
CODES += [(r, None) for r in ("M", "R", "U")]
CODES += [("pad", h) for h in range(FILL)]
CODES += [(r, tag) for r in WORDS for tag in (TILES if r in TILED else (None,))]
ENC = {code: h for h, code in enumerate(CODES)}
assert len(ENC) == len(CODES) <= 2 ** (G-1)
assert D <= SLOTS and FILL == 60 and 2*len(TILES)+6 <= 2**11
assert len(FWD) == SCALE[0] and len(REV) == SCALE[1]


def move(cell):
    letter, q = cell
    if q in (3, 4):
        return 0, q
    if letter != "s":
        return 0, 4
    return (0, 3) if q == 2 else (1, q+1)


def tableau(bit):
    u = 2 + bit
    row = [(s, 0 if i == 0 else None)
           for i, s in enumerate("s"*u + "#" + "_"*(T-u-1))]
    head = 0
    tiles = {}
    for t in range(T):
        full = [None] + row + [None]
        for x in range(T):
            tiles[x, t] = tuple(full[x:x+3])
        dx, q = move(row[head])
        row[head] = (row[head][0], None)
        head += dx
        row[head] = (row[head][0], q)
    return tiles


def build(bit, *, pay=True, delimiter=None, padding=0):
    adj = defaultdict(set)

    def link(x, y):
        assert x != y
        adj[x].add(y)
        adj[y].add(x)

    for length in LENGTHS:
        v = "center"
        for j in range(1, length+1):
            w = (length, j)
            link(v, w)
            v = w

    def data(v, code):
        idx = ENC[code]
        link(v, (3, 1))
        for h in range(G-1):
            if idx >> h & 1:
                link(v, (4+h, 1))

    for h in range(FILL):
        data(("pad", h), ("pad", h))
    for h in range(padding):
        data(("U", h), ("U", None))
    for i, tag in enumerate(CYCLE):
        data(("I", i), ("I", (tag, bit if i == 0 else 0)))
        data(("M", i), ("M", None))
        data(("R", i), ("R", None))
        link(("I", i), ("M", i))
        for h in range(i+1):
            link(("I", i), ("R", h))
    if pay and bit:
        data("P", ("P", None))
        link("P", ("M", 0))
        link("P", ("A", 1, 0))
    cells = tableau(bit if delimiter is None else delimiter)
    for family, (aa, bb, roles) in enumerate(FAMILIES):
        order = list(range(M))[::1-2*family]
        for j, i in enumerate(order, 1):
            for w in range(1 << j):
                x, t = w % T, (w // T) % T
                for r in roles:
                    if r in DISCOUNT and w == 0:
                        continue
                    p = (r, j, w)
                    tag = (cells[x, t] if j == M else cells[0, 0]) if r in TILED else None
                    data(p, (r, tag))
                    link(p, ("M", i))
                    for h in range(j):
                        if w >> h & 1:
                            link(p, ("I", order[h]))
                    if r == bb:
                        for h in range(1, j+1):
                            link(p, (aa, h, w % (1 << h)))
                    elif r != aa:
                        link(p, (aa, j, w))
                if not family and j == M:
                    if x+1 < T:
                        link(("S", M, w), ("H", M, w+1))
                    if t+1 < T:
                        link(("S", M, w), ("V", M, w+T))
    keys = list(adj)
    Random(1729+len(keys)).shuffle(keys)
    lab = {v: i for i, v in enumerate(keys, 1)}
    assert len(lab) == N + int(bit and pay) + padding
    return {lab[v]: {lab[y] for y in adj[v]} for v in keys}, lab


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



def selector(graph, roles, tags, i):
    """Evaluate local conditions using decoded unary predicates only."""
    rows, markers, cols = (roles[r] for r in ("I", "M", "R"))
    words = set().union(*(roles[r] for r in WORDS))
    col = {z: graph[z] & cols for z in rows}
    earlier = {z for z in rows if col[z] < col[i]}
    later = {z for z in rows if col[i] < col[z]}
    assert col[i] and earlier | later | {i} == rows

    def level(z):
        u = one(graph[z] & markers)
        here = graph[u] & words
        assert graph[u] & rows == {z}
        assert all(graph[v] & markers == {u} for v in here)
        return here

    def levels(zs):
        ms = {y for z in zs for y in graph[z] & markers}
        return {x for y in ms for x in graph[y] & words}

    def bit(v):
        return v in graph[i]

    tag, chosen = tags[i]
    if not earlier:
        assert tag == "X0"
    if not later:
        assert tag == "Z"
    at = level(i)
    other = {v for v in rows if tags[v][0] != "X0"}
    for rev, (aa, bb, family) in enumerate(FAMILIES):
        before, after = (later, earlier) if rev else (earlier, later)
        below, above = levels(before), levels(after | {i})
        here_a, here_b = roles[aa] & at, roles[bb] & at
        if after:
            def next_level(z):
                if rev:
                    return all(col[y] <= col[z] for y in after)
                return all(col[z] <= col[y] for y in after)
            nxt = one({z for z in after if next_level(z)})
            if not rev:
                assert tags[nxt][0] == CYCLE[(CYCLE.index(tag)+1) % len(CYCLE)]
            nxt_b = level(nxt) & roles[bb]
            assert all(graph[v] & nxt_b for v in here_a)
        assert {bit(v) for v in here_b} == {0, 1}
        assert all(graph[b] & here_a for b in here_b)
        assert all(not roles[r] & graph[i] & below for r in family)
        copies = set(family) - {aa, bb}
        match = set().union(*(roles[r] for r in copies))
        if not rev:
            match |= roles["P"]
        for v in roles[aa]:
            if v in below:
                assert {bit(w) for w in graph[v] & here_b} == {0, 1}
            if v in above:
                assert all(bit(w) == bit(v) for w in graph[v] & roles[bb])
            assert all(bit(w) == bit(v) for w in graph[v] & match)
            if not rev:
                for r in ("S", "H", "V"):
                    assert all(tags[w] == tags[v] for w in graph[v] & roles[r])
            if v in here_a:
                for r in copies:
                    if r not in DISCOUNT or graph[v] & rows:
                        assert graph[v] & roles[r] & at
                if not rev and chosen and not bit(v) and not graph[v] & other:
                    assert graph[v] & roles["P"] & at

    xs, ys = ({z for z in rows if tags[z][0][0] == axis} for axis in "XY")
    for v in roles["S"]:
        left, center, right = tags[v]
        letter, q = center
        start = not graph[v] & ys
        if start and letter == "#" and i in xs:
            assert bit(v) == (chosen or (tag == "X1" and
                                         not any(tags[y][0] == tag for y in earlier)))
        for role, axis in (("H", xs), ("V", ys)):
            nbrs = graph[v] & roles[role]
            lower = {z for z in axis if tags[z][0] < tag or
                     (tags[z][0] == tag and z in earlier)}
            flip = i in axis and lower <= graph[v]
            assert all(bit(w) == (bit(v) ^ flip) for w in nbrs)
            if not later and v in at:
                assert bool(nbrs & at) != (axis <= graph[v])
                for w in nbrs & at:
                    if role == "H":
                        assert tags[v][1:] == tags[w][:2]
                        if start:
                            assert letter + tags[w][1][0] in ("ss", "s#", "#_", "__")
                    else:
                        arrivals = []
                        for pos, cell in enumerate(tags[v], -1):
                            if cell is not None and cell[1] is not None:
                                dx, state = move(cell)
                                if pos + dx == 0:
                                    arrivals.append(state)
                        assert len(arrivals) <= 1
                        assert tags[w][1] == (letter, arrivals[0] if arrivals else None)
        if not later and v in at:
            assert (left is None) == (not graph[v] & xs)
            assert (right is None) == (xs <= graph[v])
            if start:
                assert q == (0 if left is None else None)
                assert left is not None or letter == "s"
                assert right is not None or letter == "_"
            if q is not None:
                assert right is not None or move(center)[0] != 1
                assert not ys <= graph[v] or q == 3


def passes(*args):
    try:
        selector(*args)
        return True
    except AssertionError:
        return False


def inspect(graph, lab, repeat=False):
    roles, tags, bonus = parse(graph, lab["I", 0])
    if repeat:
        sites = ["center", ("R", 0), ("a", M, 0), ("S", M, 1),
                 (L+1, 1), (L+1, L+1), (L, L), (3, 3), "P"]
        for key in sites + [("I", h) for h in range(M)]:
            assert parse(graph, lab[key]) == (roles, tags, bonus)
    passed = sum(passes(graph, roles, tags, v) for v in roles["I"])
    count = len(bonus) + passed
    return passed, min(count, len(graph)-count) >= len(graph).bit_length()


def controls():
    for bit, options, ok in [(0, {}, False), (1, {"pay": False}, False),
                             (0, {"delimiter": 1}, False), (1, {"padding": 1}, True)]:
        graph, lab = build(bit, **options)
        result = inspect(graph, lab)
        print(len(graph), "choice", bit, options, result)
        assert result[1] == ok
        del graph, lab
    graph, lab = build(1)
    assert inspect(graph, lab, True) == (M, True)
    print(len(graph), "choice 1, all levels pass, 16 parses agree")
    changes = [
        ("P", ("A", 1, 0)),                    # unpaid charge
        (("A", 1, 0), ("I", 1)),              # try to evade by later bit
        (("A", 3, 1), ("D1", 3, 1)),          # missing nonzero copy
        (("a", 3, 1), ("b", 4, 9)),           # reverse extension
        (("A", 2, 3), ("M", 2)),              # two levels
        (("I", 2), ("M", 3)),                 # next marker shared
        (("I", 6), ("R", 6)),                 # equal columns
        (("S", M, 0), ("H", M, 65)),          # replica crossing
        (("S", M, 7), ("H", M, 0)),           # horizontal wrap
        (("S", M, 8), ("V", M, 16)),          # loss of vertical test
        (("S", M, 3), ("H", M, 0)),           # missed carry
    ]
    for a, b in changes:
        x, y = lab[a], lab[b]
        graph[x] ^= {y}
        graph[y] ^= {x}
        assert not inspect(graph, lab)[1], (a, b)
        graph[x] ^= {y}
        graph[y] ^= {x}
    print(len(changes), "rejected individual edge edits")

    # Mark the middle level as bad by detaching its B points above a
    # cutoff. With 8 lower residues every preceding A has a target.
    # With 7, just that immediate predecessor loses the additional test.
    for role, previous in (("B", 2), ("b", 4)):
        marker = lab["M", 3]
        for keep in (8, 7):
            detached = [lab[role, 4, w] for w in range(keep, 16)]
            for b in detached:
                graph[b].remove(marker)
                graph[marker].remove(b)
            roles, tags, _ = parse(graph, lab["I", 0])
            failed = {i for i in range(M) if not passes(graph, roles, tags, lab["I", i])}
            assert failed == ({3} if keep == 8 else {3, previous}), (role, keep, failed)
            for b in detached:
                graph[b].add(marker)
                graph[marker].add(b)
            print(role, keep, "residues at bad marker, failed selectors", sorted(failed))
    for z in (0, 1):
        new = len(graph)+1
        graph[new] = graph[lab["A", M, z*T*T]].copy()
        for y in graph[new]:
            graph[y].add(new)
        assert inspect(graph, lab) == (M, True)
        print(len(graph), z+1, "replicas with a duplicate, excess above base", len(graph)-N)


if __name__ == "__main__":
    controls()
