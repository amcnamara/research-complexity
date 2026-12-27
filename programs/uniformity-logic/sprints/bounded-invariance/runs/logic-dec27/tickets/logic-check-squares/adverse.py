"""Adverse fixtures for the one-isolate claim. Run from the checkout root.

Only the pointed reader is imported, from its exact reviewed bytes. Everything
else, including the graphs, the small machine, and weakened controls, is local.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from math import floor
from random import Random
from subprocess import check_output

REV = "96da699cad6b69a26b11155aaf0a87ba2b5b401c"
SOURCE = "programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/pointed.py"


def reader():
    src = check_output(["git", "show", REV + ":" + SOURCE])
    assert sha256(src).hexdigest() == (
        "6b46a8c73b647fab7add5e50482c51a9070661d7c2565e3a117b1e2a8e171565"
    )
    scope = {}
    exec(compile(src, "pointed.py", "exec"), scope)
    return scope["voters"]


voters = reader()
stats = Counter()


@dataclass(frozen=True)
class Tile:
    x: bool
    y: bool
    sign: int
    digit: int
    p: int
    q: int
    carry: int
    out: int
    tag: str
    heads: tuple
    symbols: tuple


# Each enabled instruction scans two blanks. State 0 and state 1 can also stop.
# State 3 is unreachable. Its idle instruction tests headless extra components.
# The two entries for each tape give displacement and symbol to write.
OPS = {
    "start": (0, 1, ((1, 0), (0, 0))),
    "exit": (0, 2, ((-1, 0), (0, 0))),
    "A": (1, 2, ((1, 1), (0, 0))),
    "B": (1, 2, ((0, 0), (1, 1))),
    "idle": (3, 3, ((0, 0), (0, 0))),
    "end0": (0, None, ()),
    "end1": (1, None, ()),
    "end2": (2, None, ()),
}


def check(ok):
    if not ok:
        raise ValueError("rejected tile")


SIGNS = {(-1, -1), (-1, 0), (0, 1), (1, 1)}


def rule(*, initial_only=False, carries=True, common_tag=True):
    def test(a, left, right, up, down):
        check(a.x == down.x and a.y == right.y)
        check(a.sign <= 0 if a.x else (left.sign, a.sign) in SIGNS)
        check(a.sign >= 0 if a.y else (-up.sign, -a.sign) in SIGNS)
        check(not right.x or a.sign >= 0)
        check(not down.y or a.sign <= 0)
        check(1 <= a.digit <= 6 and -1 <= a.carry <= 2 and -1 <= a.out <= 2)
        check((a.p, a.q) in {(2, 1), (1, 3)})
        if not right.x:
            check((a.p, a.q, a.out) == (right.p, right.q, right.carry))
            if common_tag:
                check(a.tag == right.tag)
        if carries and not down.y:
            check(a.p * a.digit - a.q * down.digit == a.out - a.carry)

        state, target, effects = OPS[a.tag]
        if initial_only and state == 0:
            check(a.tag == "end0")
        if a.y:
            check(state == 0 and a.heads == (a.x, a.x) and a.symbols == (0, 0))
        check((target is None) == down.y)
        if target is None:
            return
        check(OPS[down.tag][0] == target)
        for i, (move, write) in enumerate(effects):
            if a.heads[i]:
                check(a.symbols[i] == 0)
                check(not (move < 0 and a.x or move > 0 and right.x))
            check(down.symbols[i] == (write if a.heads[i] else a.symbols[i]))
            # Check the tag at each source, allowing a test that deletes the
            # common-tag condition and detects a splice of two legal choices.
            def sends(src, delta):
                return src.heads[i] and OPS[src.tag][2][i][0] == delta
            hit = (sends(a, 0) or (not a.x and sends(left, 1))
                   or (not right.x and sends(right, -1)))
            check(down.heads[i] == hit)
    return test


def tableau(w, branch="A"):
    cells, h, v = [], [], []
    slope = Fraction(1)
    for j in range(w):
        p, q = (2, 1) if slope <= 3 else (1, 3)
        nxt = slope * p / q

        def carry(i):
            return p * floor(i*slope) - q * floor(i*nxt)

        for i in range(w):
            tag = "end" + str(j)
            loc, sym = (0, 0), (0, 0)
            if j == 0 and w > 1:
                tag = "exit" if branch == "exit" else "start"
            if j == 1:
                loc = (1, 0)
                if branch == "exit":  # deliberately lose a head at zero
                    loc, tag = (-1, 0), "end2"
                elif w == 3:
                    tag = ("A" if i else "B") if branch == "splice" else branch
            if j == 2:
                use_a, use_b = branch != "B", branch != "A"
                loc = (1 + use_a, int(use_b))
                sym = (int(use_a and i == 1), int(use_b and i == 0))
            cells.append(Tile(i == 0, j == 0, (i > j) - (i < j),
                              floor((i+1)*slope) - floor(i*slope),
                              p, q, carry(i), carry(i+1), tag,
                              tuple(i == a for a in loc), sym))
            h.append(w*j + (i+1) % w)
            v.append(w*((j+1) % w) + i)
        slope = nxt
    return cells, h, v


def ghost(w):
    # Two rows with a unit horizontal shift on the vertical wrap.
    a = Tile(False, False, 1, 1, 2, 1, 0, 0, "idle", (False, False), (0, 0))
    h = [j*w + (i+1) % w for j in range(2) for i in range(w)]
    v = list(range(w, 2*w)) + [(i+1) % w for i in range(w)]
    assert all(v[v[i]] == h[i] and h[v[i]] == v[h[i]] for i in range(2*w))
    return [a]*(2*w), h, v

def add_edge(g, i, j):
    assert i != j and j not in g[i] and i not in g[j]
    g[i].add(j)
    g[j].add(i)


def build(parts, alphabet, isolates=1):
    k = 10 + len(alphabet)
    c = 3 + 8 * (k+1)
    g = [set() for _ in range(isolates)]
    yes = {0} if isolates == 1 else set()
    blocks = []

    def point():
        g.append(set())
        return len(g)-1

    def extend(a):
        b = point()
        add_edge(g, a, b)
        return b

    for tiles, h, v in parts:
        tips = []
        for a in tiles:
            root, east, north = point(), point(), point()
            t = root
            for _ in range(c - int(a.x and a.y)):
                t = extend(t)
                yes.add(t)
            code = 9 + alphabet.index(a)
            ports = {}
            for b, codes in [(root, [code, 2]), (east, [3, 4, 5]), (north, [6, 7, 8])]:
                for role in codes:
                    u = b
                    for depth in range(1, k+1):
                        u = extend(u)
                        if depth == role:
                            extend(u)
                    ports[role] = u
            add_edge(g, ports[2], ports[3])
            add_edge(g, ports[code], ports[6])
            tips.append(ports)
            blocks.append((root, t, ports))
        for i, ends in enumerate(tips):
            add_edge(g, ends[4], tips[h[i]][5])
            add_edge(g, ends[7], tips[v[i]][8])
    return g, yes, blocks


def inspect(name, g, alphabet, local, expected, seed, *, gap=None):
    perm = list(range(len(g)))
    Random(seed).shuffle(perm)
    adj = [None] * len(g)
    for i, nb in enumerate(g):
        assert len(nb) <= 3 and i not in nb and all(i in g[j] for j in nb)
        adj[perm[i]] = {perm[j] for j in nb}
    result = voters(adj, alphabet, local, 1)
    diff = 2*len(result)-len(g)
    assert diff <= 0
    if expected is None:
        assert diff < 0, (name, seed)
    else:
        assert result == {perm[i] for i in expected}, (name, seed)
    if gap is not None:
        assert diff == gap, (name, seed, diff, gap)
    if not name.startswith("edit"):
        print(name, len(g), diff)
    stats["graphs"] += 1
    stats["starts"] += len(g)
    stats["half"] += int(diff == 0)
    stats["edits"] += int(name.startswith("edit"))


def adverse():
    zero, one = tableau(1), tableau(2)
    a, b, splice = [tableau(3, branch) for branch in ("A", "B", "splice")]
    left = tableau(2, "exit")
    skew = ghost(3)
    fixtures = (skew, splice, left, a, b, one, zero)
    alphabet = list(dict.fromkeys(tile for cells, _, _ in fixtures for tile in cells))
    assert alphabet[-1] == zero[0][0]
    c = 3 + 8*(len(alphabet)+11)
    print("alphabet and c", len(alphabet), c)
    for seed, part in enumerate((zero, one, a, b, splice, left)):
        g, yes, _ = build([part], alphabet)
        assert len(g) == 2*c*len(part[0])
        valid = seed < 4
        inspect("tableau"+str(seed), g, alphabet, rule(), yes if valid else None, seed,
                gap=0 if valid else None)
        if part == splice:
            inspect("split-tags", g, alphabet, rule(common_tag=False), yes, seed, gap=0)
        if valid:
            inspect("only-initial"+str(seed), g, alphabet, rule(initial_only=True),
                    yes if not seed else None, seed)
    g, yes, _ = build([zero, skew], alphabet)
    assert len(g) == 14*c
    inspect("shifted", g, alphabet, rule(initial_only=True), None, 93)
    inspect("drop-carry", g, alphabet, rule(initial_only=True, carries=False), yes, 93, gap=0)
    for j in (0, 1, 2, 3):
        g, yes, _ = build([zero, zero], alphabet, isolates=j)
        inspect("double"+str(j), g, alphabet, rule(initial_only=True), yes if j else set(),
                45+j, gap=-len(g) if j == 0 else -1 if j == 1 else -2-j)
    g, yes, blocks = build([zero, one], alphabet)
    inspect("unequal", g, alphabet, rule(), yes, 51, gap=-1)
    g.append(set())
    add_edge(g, len(g)-1, blocks[0][1])
    add_edge(g, len(g)-1, blocks[1][1])
    assert len(g) == 10*c
    inspect("unequal-bridge", g, alphabet, rule(), None, 52)


def edits():
    zero = tableau(1)
    alphabet = zero[0]
    g, yes, blocks = build([zero, zero], alphabet)
    c = 99
    assert len(g) == 4*c-1
    start, tail, tips = blocks[0]
    _, other_tail, far = blocks[1]
    only = rule(initial_only=True)
    # Replace both isolates by one and spend the spare vertex at every
    # possible subdivision in the first component, at exactly twice the image.
    edges = [(x, y) for x in range(start, blocks[1][0]) for y in sorted(g[x]) if x < y]
    for seed, (x, y) in enumerate(edges):
        m = [nb.copy() for nb in g] + [set()]
        m[x].remove(y)
        m[y].remove(x)
        add_edge(m, x, len(g))
        add_edge(m, y, len(g))
        inspect("edit subdivide", m, alphabet, only, None, seed)
    for seed, x in enumerate([tail, *tips.values()]):
        for j, y in enumerate([other_tail, *far.values()]):
            m = [nb.copy() for nb in g] + [set()]
            add_edge(m, x, len(g))
            add_edge(m, y, len(g))
            inspect("edit bridge", m, alphabet, only, None, seed*9+j)
    for d in (4, 7):
        # A nontrivial cover. The two corners still compete for one isolate.
        m = [nb.copy() for nb in g]
        for port in (tips, far):
            m[port[d]].remove(port[d+1])
            m[port[d+1]].remove(port[d])
        add_edge(m, tips[d], far[d+1])
        add_edge(m, far[d], tips[d+1])
        inspect("cross"+str(d), m, alphabet, only, yes, d, gap=-1)
    print("subdivisions and bridges", len(edges), 81)


if __name__ == "__main__":
    adverse()
    edits()
    print(dict(stats))
