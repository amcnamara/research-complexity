"""Test the two-name decoder of arms.md by unary sets on cubic graphs.

The reader receives no certificate or labels. Blocks of vertices stay
sets unless required to be singletons. The cap routines are for building
inputs and verifying promises only.
"""
from dataclasses import dataclass
from functools import cache
from random import Random
from caps import edge, long_cycles, minimum_small, small_full


@dataclass(frozen=True)
class Params:
    g: int
    h: int
    P: int
    q: int

    def __post_init__(self):
        V = 2**(self.h+1)
        m = max(3, (self.q+self.h+self.g+9+V-1)//V)
        a, b, r = self.P*m, V*m-1, 3*self.P-1
        k = a+b
        C = 2+6*(a*V+b*self.P)
        assert C == 2*(6*a*V-r) and r <= a
        assert self.q+5+a-1+self.h+2 <= k and k >= max(self.g, V)
        for key, value in zip("VmabrkC", (V, m, a, b, r, k, C)):
            object.__setattr__(self, key, value)


def cubic(g):
    return all(len(row) == 3 and x not in row and all(x in g[y] for y in row)
               for x, row in enumerate(g))


def fixture(girth, q=2):
    h = {3: 3, 4: 3, 5: 4}[girth]
    short = minimum_small(girth, h-1)
    return Params(girth, h, len(short)+1, q), short, small_full(girth, h)


@dataclass
class Intended:
    x: int
    y: int
    votes: set
    tips: dict
    records: dict


def make(fix, labels, right, up, changes=None, seed=520):
    p, short, big = fix
    changes = {} if changes is None else changes
    assert sorted(right) == sorted(up) == list(range(len(labels)))
    assert all(0 <= j < p.q for j in labels)
    g = []

    def point():
        g.append(set())
        return len(g)-1

    def attach(u, cap):
        z = len(g)
        g.extend([{v+z for v in row} for row in cap])
        edge(g, u, z)
        return range(z, len(g))

    cells = []
    for c, j in enumerate(labels):
        x, y = point(), point()
        tips, votes, records = {}, set(), {}
        for code in (1, 2, 3, 4, 5, 6+j):
            v = x if code <= 3 else y
            for i in range(1, p.k+1):
                u = point()
                edge(g, v, u)
                voting = code <= i < code+p.a
                data = changes.get((c, code, i), big if voting else short)
                sites = attach(u, data)
                records[code, i] = u, sites
                if voting:
                    votes.update(sites)
                    if not (code == 1 and i <= p.r):
                        votes.add(u)
                v = u
            tips[code] = v
        edge(g, tips[1], tips[6+j])
        cells.append(Intended(x, y, votes, tips, records))
    for i, c in enumerate(cells):
        edge(g, c.tips[2], cells[right[i]].tips[3])
        edge(g, c.tips[4], cells[up[i]].tips[5])

    ids = list(range(len(g)))
    Random(seed).shuffle(ids)
    shuffled = [None]*len(g)
    for u, row in enumerate(g):
        shuffled[ids[u]] = {ids[v] for v in row}
    coords = [Intended(ids[c.x], ids[c.y], {ids[u] for u in c.votes},
                       {i: ids[u] for i, u in c.tips.items()},
                       {key: (ids[v], [ids[x] for x in seq])
                        for key, (v, seq) in c.records.items()}) for c in cells]
    assert cubic(shuffled) and long_cycles(shuffled, p.g)
    return shuffled, coords


def need(b):
    if not b:
        raise ValueError("rejected")


def one(s):
    need(len(s) == 1)
    return next(iter(s))


def layers(g, origin, limit, avoid=None):
    # Numeric depths record membership in the successive unary layers.
    # reach[x] records the last nonempty continuation test through x.
    row = [{origin}]
    level = {origin: 0}
    for i in range(1, limit+1):
        nxt = {y for x in row[-1] for y in g[x] if y not in level and y != avoid}
        if not nxt:
            break
        row.append(nxt)
        level.update(dict.fromkeys(nxt, i))
    reach = {}
    for i in range(len(row)-1, -1, -1):
        for x in row[i]:
            reach[x] = max((reach[y] for y in g[x] if level.get(y) == i+1), default=i)
    return row, level, reach


@dataclass
class Cell:
    x: int
    y: int
    label: int
    points: set
    votes: set
    tips: dict


def uniform(c, left, right, down, up):
    need(c == left == right == down == up)


def reader(g, p, rule=uniform):
    h, k, B = p.h, p.k, p.h+1

    @cache
    def site(s):
        # A unique neighbor fails to continue to layer h+2.
        _, _, reach = layers(g, s, h+2)
        z = one({v for v in g[s] if reach[v] < h+2})
        row, dist, _ = layers(g, z, h, avoid=s)
        branch = set(dist)
        need(all(g[u] <= branch | {s} if u == z else g[u] <= branch for u in branch))
        return z, branch, len(row)-1 == h

    def next_site(prev, s):
        z, _, _ = site(s)
        need(prev in g[s] and prev != z)
        return one(g[s]-{z, prev})

    @cache
    def near(s):
        last = p.q+5+p.a-1
        row, level, reach = layers(g, s, last+h+2)
        for i in range(1, min(last+1, len(row))):
            cand = set()
            for x in row[i]:
                ahead = {w for w in g[x] if level.get(w) == i+1}
                if ahead and all(reach[w] >= i+h+2 for w in ahead):
                    cand.add(x)
            if cand:
                return one(cand)
        raise ValueError("no hub")

    @cache
    def ports(u):
        limit = p.q+5
        row, level, reach = layers(g, u, limit+h+2)
        classes, used = {}, set()
        for i in range(1, min(limit+1, len(row))):
            selected = {x for x in row[i] if reach[x] >= i+h+2
                        and any(level.get(w) == i+1 and reach[w] == i+h+1 for w in g[x])}
            if not selected:
                continue
            for j in range(i-1, 0, -1):
                selected = {x for x in row[j] if selected & g[x]}
            if selected-used:
                classes[i] = one(selected-used)
                used.update(selected)
        need(used == g[u])
        return classes

    def cross(u, code):
        prev, x = u, ports(u)[code]
        for _ in range(2*k):
            prev, x = x, next_site(prev, x)
        return x

    @cache
    def owner(hub):
        c = set(ports(hub))
        if c == {1, 2, 3}:
            return hub
        j = one(c-{4, 5})
        need(j >= 6 and c == {4, 5, j})
        return cross(hub, j)

    @cache
    def weak(x):
        need(set(ports(x)) == {1, 2, 3})
        y = cross(x, 1)
        j = one(set(ports(y))-{4, 5})
        need(j >= 6 and set(ports(y)) == {4, 5, j} and x != y)
        points, votes, tips = {x, y}, set(), {}
        for hub in (x, y):
            for code, at in ports(hub).items():
                prev = hub
                for i in range(1, k+1):
                    _, cap, long = site(at)
                    need(long == (code <= i < code+p.a))
                    need(at not in cap and at not in points and points.isdisjoint(cap))
                    points.add(at)
                    points.update(cap)
                    if long:
                        votes.update(cap)
                        if not (code == 1 and i <= p.r):
                            votes.add(at)
                    prev, at = at, next_site(prev, at)
                tips[code] = prev, at
        need(tips[1] == tips[j][::-1])
        return Cell(x, y, j-6, points, votes, tips)

    @cache
    def checked(x):
        mine = weak(x)
        out = {}
        for code, back in ((2, 3), (3, 2), (4, 5), (5, 4)):
            prev, at = mine.tips[code]
            for _ in range(k):
                prev, at = at, next_site(prev, at)
            z = owner(at)
            other = weak(z)
            need(at == (z if code < 4 else other.y))
            need(other.tips[back] == mine.tips[code][::-1])
            need(z == x or mine.points.isdisjoint(other.points))
            out[code] = z
        return out

    @cache
    def good(x):
        step = checked(x)
        for z in step.values():
            checked(z)
        hv, vh = checked(step[2])[4], checked(step[4])[2]
        need(hv == vh)
        checked(hv)
        rule(weak(x).label, *(weak(step[i]).label for i in (3, 2, 5, 4)))
        return weak(x).votes

    def read(f):
        row, _, reach = layers(g, f, 3*B)
        for d, layer in enumerate(row[:B+1]):
            try:
                s = one({x for x in layer if reach[x] >= d+2*B})
                _, cap, long = site(s)
                need(long and (s == f or f in cap))
                x = owner(near(s))
                need(f in good(x))
                return x
            except (KeyError, ValueError):
                pass
        return None

    return read, weak, checked


def all_starts(g, p, rule=uniform):
    assert cubic(g) and long_cycles(g, p.g)
    read, weak, checked = reader(g, p, rule)
    hits = {u: v for u in range(len(g)) if (v := read(u)) is not None}
    seen = set()
    for r in set(hits.values()):
        checked(r)
        c = weak(r)
        assert seen.isdisjoint(c.points)
        seen.update(c.points)
        assert all(u in c.votes for u in hits if hits[u] == r)
        assert 2*len(c.votes) <= len(c.points)
    assert 2*len(hits) <= len(seen) <= len(g)
    if 2*len(hits) == len(g):
        assert len(g) == p.C*len(set(hits.values()))
    return hits


def heawood():
    # Incidence using the translates of the difference set {0,1,3}.
    # Subdivide an edge to get the specified root zero.
    from caps import root_graph, is_cap
    edges = [(i+1, j+8) for i in range(7) for j in range(7)
             if (i-j) % 7 in {0, 1, 3} and (i, j) != (0, 0)]
    cap = root_graph(15, edges+[(0, 1), (0, 8)])
    assert is_cap(cap, 6, 4)
    return Params(6, 5, 16, 2), cap, small_full(6, 5)


def examples():
    total = graphs = 0
    for fix in [fixture(i) for i in (3, 4, 5)]+[heawood()]:
        p = fix[0]
        g, (c,) = make(fix, [1], [0], [0])
        hits = all_starts(g, p)
        assert hits == {x: c.x for x in c.votes}
        assert 2*len(hits) == len(g) == p.C
        total += len(g)
        graphs += 1
        print("one cell", p.g, "height", p.h, "size", p.C, "true", len(hits))
    fix = fixture(3)
    for i, (labs, h, v) in enumerate([
        ([0, 0], [1, 0], [1, 0]),
        ([1, 0], [1, 0], [0, 1]),
        ([0, 1, 0], [1, 0, 2], [1, 0, 2]),
        ([0]*3, [1, 0, 2], [0, 2, 1]),
        ([1]*4, [1, 0, 3, 2], [2, 3, 0, 1]),
    ]):
        g, cells = make(fix, labs, h, v, seed=804+i)
        predicted = {u: c.x for j, c in enumerate(cells) if v[h[j]] == h[v[j]]
                     and all(labs[a] == labs[j] for a in (h[j], v[j], h.index(j), v.index(j)))
                     for u in c.votes}
        assert all_starts(g, fix[0]) == predicted
        total += len(g)
        graphs += 1
        print("permutations", i, "size", len(g), "true", len(predicted))
    print("graphs", graphs, "starts", total)


if __name__ == "__main__":
    examples()
