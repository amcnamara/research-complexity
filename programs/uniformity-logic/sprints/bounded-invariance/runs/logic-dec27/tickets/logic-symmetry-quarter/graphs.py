"""Pointed simple graphs. Test a one-bit source requiring the bit on each Y row."""
from functools import cache
from itertools import product
from random import Random

from arithmetic import length, nearest
from products import row_ok


def parameters():
    for m in range(1, 100):
        s = 28*m*m-1
        slots = {"X": 24*m, "Y": 32*m, "Z": 16}
        roles = [(t, i) for t, v in slots.items() for i in range(v)]
        roles += [("P"+t, i) for t, size in [("X", 4), ("Y", 8)] for i in range(size)]
        code = len(roles).bit_length()
        g = code+1
        f = g+3
        f += (s-g*(g+5)//2-f-2) % 2
        guide = (s-g*(g+5)//2-f-2)//2
        if guide > g+4:
            arms = list(range(3, g+3)) + [f, guide, guide+1]
            assert 1+sum(arms) == s
            return m, slots, roles, code, arms
    raise AssertionError


M, SLOTS, ROLES, CODE, ARMS = parameters()


def join(g, x, y):
    assert x != y and x not in g[y] and y not in g[x]
    g[x].add(y)
    g[y].add(x)


def generate(x, y, seed, reverse=True):
    # Allocate each position by name, then hide all names by relabelling.
    g, names = [], {}
    def point(key):
        names[key] = len(g)
        g.append(set())
        return len(g)-1
    hub = point("hub")
    marks = []
    for d in ARMS:
        prev = hub
        for j in range(d):
            v = point((d, j))
            join(g, prev, v)
            if j == 0:
                marks.append(v)
            prev = v

    def data(key, role):
        v = point(key)
        mask = ROLES.index(role)+1
        for i in range(CODE):
            if mask >> i & 1:
                join(g, marks[i], v)
        return v

    def star(t, k):
        v = data((t, k, 0), (t, 0))
        for i in range(1, SLOTS[t]):
            w = data((t, k, i), (t, i))
            join(g, v, w)
        return v

    for t, n in [("X", x), ("Y", y)]:
        for i in range(n):
            star(t, i)
            if t == "Y":
                join(g, names[t, i, 2], marks[CODE])
        for i, j in product(range(n), repeat=2):
            if i >= j:
                join(g, names[t, i, 2], names[t, j, 3])
            if t == "Y" and (i <= j if reverse else i >= j):
                join(g, names[t, i, 2], names[t, j, 4])
            for k in range(4 if t == "X" else 8):
                v = data(("P"+t, i, j, k), ("P"+t, k))
                join(g, v, names[t, i, 0])
                join(g, v, names[t, j, 1])
    for i, j in product(range(x), range(y)):
        v = star("Z", (i, j))
        join(g, v, names["X", i, 0])
        join(g, v, names["Y", j, 0])
    p = list(range(len(g)))
    Random(seed).shuffle(p)
    graph = [None]*len(g)
    for v in range(len(g)):
        graph[p[v]] = {p[w] for w in g[v]}
    return graph, {k: p[v] for k, v in names.items()}


def allowed(a, b):
    if a[0] == b[0] and a[0] in SLOTS:
        if a[1] == 0 < b[1] or b[1] == 0 < a[1]:
            return True
        lo, hi = sorted((a[1], b[1]))
        return lo == 2 and ((a[0] in ("X", "Y") and hi == 3) or
                            (a[0] == "Y" and hi == 4))
    for u, v in [(a, b), (b, a)]:
        if u[0] == "P"+v[0] and v[1] in (0, 1):
            return True
        if u == ("Z", 0) and v in (("X", 0), ("Y", 0)):
            return True
    return False


def layers(g, pin, limit):
    out = [{pin}]
    seen = {pin}
    for _ in range(limit):
        nxt = {w for v in out[-1] for w in g[v]} - seen
        out.append(nxt)
        seen |= nxt
    return out, len(seen)


def parse(g):
    guide = ARMS[-2]
    @cache
    def from_center(hub):
        depth, _ = layers(g, hub, guide+2)
        slots = [hub]
        marks = []
        for d in ARMS:
            group = {v for v in depth[d] if not g[v] & depth[d+1]}
            path = []
            for i in range(d, 0, -1):
                if len(group) != 1:
                    return None
                v, = group
                path.append(v)
                group = g[v] & depth[i-1]
            path.reverse()
            marks.append(path[0])
            slots.extend(path)
            for i, v in enumerate(path):
                need = {path[i-1] if i else hub}
                if i+1 < d:
                    need.add(path[i+1])
                if not need <= g[v]:
                    return None
                if i or d > ARMS[CODE]:
                    if g[v] != need:
                        return None
        if len(set(slots)) != len(slots) or g[hub] != set(marks):
            return None
        data = set(range(len(g))) - set(slots)
        if not data <= depth[2]:
            return None
        roles = {r: set() for r in ROLES}
        kind = {}
        bits = set()
        for v in data:
            num = sum(1 << i for i in range(CODE) if marks[i] in g[v])
            if not 1 <= num <= len(ROLES):
                return None
            role = ROLES[num-1]
            kind[v] = role
            roles[role].add(v)
            if marks[CODE] in g[v]:
                if role != ("Y", 2):
                    return None
                bits.add(v)
        for j, v in enumerate(marks[:CODE+1]):
            if g[v]-data != {hub, slots[2+sum(ARMS[:j])]}:
                return None
        if not roles["X", 0] or not roles["Y", 0]:
            return None
        if any(not allowed(kind[v], kind[w]) for v in data for w in g[v] & data):
            return None
        return slots, roles, kind, bits

    @cache
    def from_tip(f):
        depth, _ = layers(g, f, guide+1)
        group = depth[guide+1] if len(depth[guide+1]) == 1 else depth[guide]
        return from_center(next(iter(group))) if len(group) == 1 else None

    # Independently start each distance test. Cache only identical tips and centers.
    for pin in range(len(g)):
        depth, size = layers(g, pin, 2*guide+1)
        last = next(layer for layer in reversed(depth) if layer)
        yield from_tip(next(iter(last))) if len(last) == 1 and size == len(g) else None

def evaluate(g):
    layout = list(parse(g))
    first = layout[0]
    assert all(shape is first for shape in layout)
    if first is None:
        return 0
    slots, roles, kind, bits = first

    @cache
    def certified(root):
        t, idx = kind[root]
        assert idx == 0 and t in SLOTS
        group = [root]
        for j in range(1, SLOTS[t]):
            partner = g[root] & roles[t, j]
            if len(partner) != 1:
                return False
            v, = partner
            if g[v] & roles[t, 0] != {root}:
                return False
            group.append(v)
        if t == "Z":
            endpoints = [g[root] & roles[s, 0] for s in ("X", "Y")]
            if not all(len(touch) == 1 for touch in endpoints):
                return False
            a, b = (next(iter(touch)) for touch in endpoints)
            return (certified(a) and certified(b)
                    and g[a] & g[b] & roles["Z", 0] == {root})
        for k in range(4 if t == "X" else 8):
            for i in (0, 1):
                incident = g[group[i]] & roles["P"+t, k]
                if any(g[v] & roles[t, i] != {group[i]} for v in incident):
                    return False
                if any(not g[v] & incident for v in roles[t, 1-i]):
                    return False
        for j in ((3, 4) if t == "Y" else (3,)):
            rows = [group[2]] + list(roles[t, 2] - {group[2]})
            # row_ok expects column zero to be that of the designated row.
            cols = [group[j]] + list(roles[t, j] - {group[j]})
            table = [{k for k, v in enumerate(cols) if v in g[w]} for w in rows]
            if not row_ok(table, 0):
                return False
        return t == "X" or group[2] in bits

    hits = set(slots[:4*M*M])
    for pin, (t, j) in kind.items():
        if t not in SLOTS or j >= (4 if t == "Z" else 4*M):
            continue
        roots = {pin} if j == 0 else g[pin] & roles[t, 0]
        if len(roots) == 1 and certified(next(iter(roots))):
            hits.add(pin)
    return len(hits)


def run():
    total = tests = 0
    def trial(g, expected, passing):
        nonlocal total, tests
        b = evaluate(g)
        if expected is not None:
            assert b == expected, (b, expected)
        n = len(g)
        assert (8*b*(n-b) >= n*n) == passing, (n, b, passing)
        total += n
        tests += 1

    for y in (1, 2, 3):
        x = nearest(y+M)-M
        for offset in (-1, 0, 1):
            for reverse in (False, True):
                g, _ = generate(x+offset, y, 20*y+offset, reverse)
                assert (len(g) == length(y+M)) == (offset == 0)
                trial(g, 4*(M+x+offset)*(M+y), offset == 0)
    y = 2
    x = nearest(y+M)-M
    g, labels = generate(x, y, 71)
    # One failed source check eliminates all cross groups touching that row.
    b = 4*(M+x)*(M+y)
    def toggle(u, v, expected=None):
        h = [s.copy() for s in g]
        i, j = labels[u], labels[v]
        h[i] ^= {j}
        h[j] ^= {i}
        trial(h, expected, False)
    toggle(("Y", 0, 2), (ARMS[CODE], 0), b-4*(M+x))
    toggle(("X", 1, 1), ("PX", 0, 0, 0))
    toggle(("Y", 0, 0), ("Y", 1, 1))
    toggle(("Z", (0, 0), 0), ("Z", (0, 0), 8), b-4)
    toggle(("Z", (0, 0), 0), ("X", 1, 0), b-8)
    toggle(("Y", 0, 2), ("Y", 0, 3))
    toggle((ARMS[-1], ARMS[-1]-1), "hub", 0)
    toggle(("X", 0, 2), (ARMS[CODE], 0), 0)
    for v in [("PX", 0, 0, 0), ("Y", 0, 0), ("Z", (0, 0), 0), ("X", 0, 2)]:
        h = [s.copy() for s in g]+[set()]
        for w in g[labels[v]]:
            join(h, w, len(g))
        trial(h, b if v[0] == "PX" else None, False)
    print("M", M, "graphs", tests, "pointed trials", total)


if __name__ == "__main__":
    run()
