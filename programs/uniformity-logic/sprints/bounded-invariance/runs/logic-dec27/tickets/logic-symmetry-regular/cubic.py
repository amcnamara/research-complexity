"""Degree-three cells and the unary tests from a first point.

The reader receives adjacency, alphabet size and a finite local rule.
Vertex numbers are shuffled. Encoder coordinates stay outside the reader.
"""
from dataclasses import dataclass
from functools import cache
from random import Random


def need(p):
    if not p:
        raise ValueError("rejected")


def one(s):
    need(len(s) == 1)
    return next(iter(s))


def cubic(g):
    return all(len(row) == 3 and i not in row and all(i in g[j] for j in row)
               for i, row in enumerate(g))


def cost(q):
    return 64*(q+9)+128


@dataclass
class Intended:
    root: int
    votes: set
    tail: list
    arms: dict
    caps: dict
    tips: dict


def make(labels, h, v, q, seed=19):
    k = q+9
    n = len(labels)
    assert sorted(h) == sorted(v) == list(range(n))
    assert all(0 <= j < q for j in labels)
    pts = list(range(n*cost(q)))
    Random(seed).shuffle(pts)
    g = [set() for _ in pts]

    def edge(x, y):
        assert x != y and y not in g[x]
        g[x].add(y)
        g[y].add(x)

    def diamond(at):
        a, b, c, d = [pts.pop() for _ in range(4)]
        for x, y in [(at, a), (a, b), (a, c), (b, c), (b, d), (c, d)]:
            edge(x, y)
        return a, b, c, d

    def cap(at):
        z = pts.pop()
        edge(at, z)
        block = diamond(z)
        edge(z, block[-1])
        return z, *block

    cells = []
    for j in labels:
        r, x, y = pts.pop(), pts.pop(), pts.pop()
        arms, caps, tips = {}, {}, {}
        for hub, codes in [(r, (1, 8+j)), (x, (2, 3, 4)), (y, (5, 6, 7))]:
            for s in codes:
                at = hub
                row = []
                for i in range(1, k+1):
                    row.append(diamond(at))
                    at = row[-1][-1]
                    if i == s:
                        m = pts.pop()
                        edge(at, m)
                        caps[s] = (m, *cap(m))
                        at = m
                tips[s] = at
                arms[s] = row
        edge(tips[1], tips[2])
        edge(tips[8+j], tips[5])
        tail = []
        at = r
        for _ in range(8*k+18):
            tail.append(diamond(at))
            at = tail[-1][-1]
        caps[0] = cap(at)
        votes = {i for row in tail[2:] for i in row}
        cells.append(Intended(r, votes, tail, arms, caps, tips))
    for i, c in enumerate(cells):
        edge(c.tips[3], cells[h[i]].tips[4])
        edge(c.tips[6], cells[v[i]].tips[7])
    assert not pts and cubic(g)
    return g, cells


def root_from_start(g, f, k):
    # Lateral means having a neighbor in the same distance layer.
    # Keep all layers in the test to make the predicate explicit.
    seen = {f}
    layers = [{f}]
    plain = [{f}]
    for depth in range(1, 3*(8*k+18)+4):
        row = {v for u in layers[-1] for v in g[u] if v not in seen}
        need(row)
        layers.append(row)
        seen.update(row)
        plain.append({u for u in row if not g[u] & row})
        d = depth-3
        if d < 7:
            continue
        end = {u for u in layers[d+2] if g[u] & row}
        step = {u for u in plain[d+1] if g[u] & end}
        cand = {u for u in plain[d] if g[u] & plain[d-1] and g[u] & step}
        if cand:
            return one(cand)
    raise ValueError("no root")


# Adapted from logic-symmetry-degree/ports.py at
# 65c92b2356fd6c203e4bb7815879cd642ee42c06.
def terminal_depths(g, f, radius):
    """For each first neighbor, terminal distances on increasing-layer paths."""
    first = {v: set() for v in g[f]}
    level = {v: {v} for v in g[f]}
    seen = {f} | set(level)
    for i in range(1, radius+1):
        after = {}
        for v, sources in level.items():
            forward = g[v]-seen
            if not forward:
                for a in sources:
                    first[a].add(i)
            for w in forward:
                after.setdefault(w, set()).update(sources)
        if not after:
            break
        level = after
        seen.update(level)
    return first


@dataclass
class Weak:
    points: set
    votes: set
    hubs: tuple
    label: int
    tips: dict


def reader(g, q, rule):
    """Use one() for a unary singleton check, never order the middle pair."""
    k = q+9

    def neighbors(s):
        return {v for u in s for v in g[u]}

    def clique(s):
        return bool(s) and all(s-{x} <= g[x] for x in s)

    @cache
    def port(u):
        out = {}
        for first, depths in terminal_depths(g, u, 3*k).items():
            code = 0
            if depths:
                d = one(depths)
                code = (d-4)//3
                need(d == 3*code+4 and 1 <= code <= k-2)
            need(code not in out)
            out[code] = first
        return out

    def cap(prev, z, take):
        a = g[z]-{prev}
        b = neighbors(a)-{z}
        need(prev in g[z] and not a & b and clique(b))
        need(all(g[u] == b | {z} for u in a))
        need(all(g[u] == (b-{u}) | a for u in b))
        take({z}, a, b)

    def block(prev, a, take):
        pair = g[a]-{prev}
        need(prev in g[a] and clique(pair))
        b = one(neighbors(pair)-pair-{a})
        need(all(g[u] == (pair-{u}) | {a, b} for u in pair))
        need(pair <= g[b])
        nxt = one(g[b]-pair)
        take({a}, pair, {b})
        return b, nxt, pair | {a, b}

    def marker(prev, z, take):
        first = g[z]-{prev}
        second = neighbors(first)-{z}
        lateral = {v for v in second if g[v] & second}
        nxt = one(first & neighbors(lateral))
        close = one(first-{nxt})
        take({z})
        cap(z, close, take)
        return z, nxt

    def ignore(*parts):
        pass

    def half(prev, a, take, reverse=False):
        code = 0
        for i in range(1, k+1):
            prev, a, _ = block(prev, a, take)
            if i < k and not clique(g[a]-{prev}):
                need(not code)
                code = k-i if reverse else i
                prev, a = marker(prev, a, take)
        need(1 <= code <= k-2)
        return prev, a, code

    def across(hub, start, end=None):
        a, b, code = half(hub, port(hub)[start], ignore)
        need(code == start)
        _, dest, other = half(a, b, ignore, reverse=True)
        need(end is None or end == other)
        return dest

    @cache
    def weak(r):
        p = port(r)
        s = one(set(p)-{0, 1})
        need(s >= 8 and set(p) == {0, 1, s})
        x, y = across(r, 1, 2), across(r, s, 5)
        points, tips, votes = set(), {}, set()

        def fresh(*parts):
            for part in parts:
                need(part and not points & part)
                points.update(part)

        fresh({r}, {x}, {y})
        for u, codes in [(r, (0, 1, s)), (x, (2, 3, 4)), (y, (5, 6, 7))]:
            need(set(port(u)) == set(codes))
            for code in codes:
                if code:
                    a, b, got = half(u, port(u)[code], fresh)
                    need(got == code)
                    tips[code] = a, b
        for a, b in [(1, 2), (s, 5)]:
            need(tips[a] == tips[b][::-1])
        prev, first = r, p[0]
        for i in range(8*k+18):
            prev, first, part = block(prev, first, fresh)
            if i >= 2:
                votes.update(part)
        cap(prev, first, fresh)
        assert len(points) == 2*len(votes) == cost(q)
        return Weak(points, votes, (x, y), s-8, tips)

    @cache
    def checked(r):
        cell = weak(r)
        out = {}
        for i, j in [(3, 4), (4, 3), (6, 7), (7, 6)]:
            a, b = cell.tips[i]
            _, hub, code = half(a, b, ignore, reverse=True)
            need(code == j)
            z = across(hub, 2 if i < 5 else 5)
            need(weak(z).hubs[int(i > 5)] == hub)
            need(weak(z).tips[j] == (b, a))
            out[i] = z
        return out

    @cache
    def good(r):
        step = checked(r)
        for z in step.values():
            checked(z)
        hv, vh = checked(step[3])[6], checked(step[6])[3]
        checked(hv)
        checked(vh)
        need(hv == vh)
        rule(weak(r).label, *(weak(step[i]).label for i in (4, 3, 7, 6)))
        return weak(r)

    def read(f):
        try:
            r = root_from_start(g, f, k)
            need(f in good(r).votes)
            return r
        except (KeyError, ValueError):
            return None

    return read, weak, checked


def uniform(c, left, right, down, up):
    need(c == left == right == down == up)


def all_starts(g, q, rule=uniform):
    assert cubic(g)
    read, weak, _ = reader(g, q, rule)
    hits = {i: x for i in range(len(g)) if (x := read(i)) is not None}
    seen = set()
    for r in set(hits.values()):
        cell = weak(r)
        assert not cell.points & seen
        seen.update(cell.points)
        assert all(i in cell.votes for i, x in hits.items() if x == r)
    assert 2*len(hits) <= len(seen) <= len(g)
    return hits


def intended():
    total = graphs = 0
    for q in (1, 2, 4, 11):
        g, (c,) = make([q-1], [0], [0], q)
        assert all_starts(g, q) == {v: c.root for v in c.votes}
        assert not any(c.votes.intersection(xs) for xs in c.caps.values())
        total += len(g)
        graphs += 1
    for i, (labels, h, v) in enumerate([
        ([0, 0], [1, 0], [1, 0]),
        ([1, 0], [1, 0], [0, 1]),
        ([0, 1, 0], [1, 0, 2], [1, 0, 2]),
        ([1]*3, [1, 0, 2], [0, 2, 1]),
        ([0]*4, [1, 0, 3, 2], [2, 3, 0, 1]),
    ]):
        g, cells = make(labels, h, v, 2, seed=90+i)
        expected = {f: c.root for j, c in enumerate(cells)
                    if v[h[j]] == h[v[j]]
                    and all(labels[u] == labels[j] for u in (h[j], h.index(j), v[j], v.index(j)))
                    for f in c.votes}
        assert all_starts(g, 2) == expected
        total += len(g)
        graphs += 1
    print("shuffled graphs", graphs, "pointed evaluations", total)


if __name__ == "__main__":
    intended()
