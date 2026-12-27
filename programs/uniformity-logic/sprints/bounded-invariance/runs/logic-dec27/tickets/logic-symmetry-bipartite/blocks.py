"""Two-exit units for the bipartite balance translation.

Tests use integer vertex labels only as handles on unary sets. Only the
constructor and assertions use the intended positions and the two parts.
"""
from dataclasses import dataclass
from functools import cache
from random import Random


def need(b):
    if not b:
        raise ValueError("failed test")


def one(s):
    need(len(s) == 1)
    return next(iter(s))


def union(g, subset):
    return {y for x in subset for y in g[x]}


def cubic(g):
    return all(len(row) == 3 and x not in row and all(x in g[y] for y in row)
               for x, row in enumerate(g))


def parts(g):
    color = {}
    for u in range(len(g)):
        if u in color:
            continue
        color[u] = 0
        todo = [u]
        while todo:
            x = todo.pop()
            for y in g[x]:
                if y not in color:
                    color[y] = 1-color[x]
                    todo.append(y)
                elif color[y] == color[x]:
                    return None
    return color


def edge(g, u, v):
    assert u != v and v not in g[u]
    g[u].add(v)
    g[v].add(u)


def cost(q):
    return 2+6*(8*(q+5)+6)


def add_unit(g, long):
    # The two sites at the ends are directly adjacent. Between them
    # the detour has 4 or 8 groups, some of which are pairs of twins.
    path = []
    for width in (1,)+(1, 2, 2, 1)*(1+long)+(1,):
        group = list(range(len(g), len(g)+width))
        g.extend(set() for _ in group)
        if path:
            for x in path[-1]:
                for y in group:
                    edge(g, x, y)
        path.append(group)
    u, v = path[0][0], path[-1][0]
    edge(g, u, v)
    return path


def voters(path):
    indices = (0, 1, -2, -1) if len(path) == 6 else (0, 1, 2, -3, -1)
    return {u for i in indices for u in path[i]}


@dataclass
class Plan:
    x: int
    y: int
    units: dict
    tips: dict
    eligible: set

    def rename(self, ids):
        paths = {key: [[ids[u] for u in row] for row in path]
                 for key, path in self.units.items()}
        return Plan(ids[self.x], ids[self.y], paths,
                    {s: ids[t] for s, t in self.tips.items()},
                    {ids[u] for u in self.eligible})


def make(q, labels, h, v, seed=290):
    k = q+5
    assert labels and all(0 <= j < q for j in labels)
    assert sorted(h) == sorted(v) == list(range(len(labels)))
    g, plans = [], []
    for label in labels:
        x, y = len(g), len(g)+1
        g.extend([set(), set()])
        tips, paths, eligible = {}, {}, {x}
        for s in (1, 2, 3, 4, 5, 6+label):
            prev = x if s <= 3 else y
            for i in range(1, k+1):
                path = add_unit(g, i == s)
                paths[s, i] = path
                edge(g, prev, path[0][0])
                prev = path[-1][0]
                eligible.update(voters(path))
            tips[s] = prev
        edge(g, tips[1], tips[6+label])
        assert len(eligible)*2 == cost(q)
        plans.append(Plan(x, y, paths, tips, eligible))
    for i, c in enumerate(plans):
        edge(g, c.tips[2], plans[h[i]].tips[4])
        edge(g, c.tips[3], plans[v[i]].tips[5])
    ids = list(range(len(g)))
    Random(seed).shuffle(ids)
    out = [None]*len(g)
    for i, row in enumerate(g):
        out[ids[i]] = {ids[j] for j in row}
    plans = [c.rename(ids) for c in plans]
    assert cubic(out) and len(out) == cost(q)*len(labels)
    colors = parts(out)
    assert colors is not None and all(colors[c.x] != colors[c.y] for c in plans)
    return out, plans


def layers(g, origin, limit):
    # reach[x] is the last layer reachable through x by forward steps.
    row, depth = [{origin}], {origin: 0}
    for i in range(1, limit+1):
        nxt = union(g, row[-1]) - depth.keys()
        if not nxt:
            break
        row.append(nxt)
        depth.update(dict.fromkeys(nxt, i))
    reach = {}
    for i in reversed(range(len(row))):
        for x in row[i]:
            reach[x] = max((reach[y] for y in g[x] if depth[y] == i+1), default=i) if i < limit else i
    return row, depth, reach


def detour(g, p, z, r, pieces):
    # p and r are the sites, z is the detour neighbor at p.
    prev, root = p, z
    groups = [{p}]
    for _ in range(pieces):
        a = g[root]-{prev}
        b = union(g, a)-{root}
        w = one(union(g, b)-a)
        nxt = one(g[w]-b)
        need(a and b and g[root] == a | {prev} and g[w] == b | {nxt})
        need(all(g[v] == b | {root} for v in a))
        need(all(g[v] == a | {w} for v in b))
        groups.extend([{root}, a, b, {w}])
        prev, root = w, nxt
    need(root == r)
    groups.append({r})
    seen = set()
    for group in groups:
        need(seen.isdisjoint(group))
        seen.update(group)
    return groups

def layer_tests(g, q):
    k = q+5

    @cache
    def root(s):
        _, _, reach = layers(g, s, 6)
        return one({x for x in g[s] if reach[x] < 6})

    def advance(before, s):
        z = root(s)
        need(before in g[s] and before != z)
        return one(g[s]-{before, z})

    @cache
    def near(s):
        row, depth, reach = layers(g, s, 2*k+6)
        for i in range(1, min(len(row), 2*k+1)):
            cand = set()
            for x in row[i]:
                ahead = [w for w in g[x] if depth[w] == i+1]
                if ahead and all(reach[w] >= i+6 for w in ahead):
                    cand.add(x)
            if cand:
                return one(cand)
        raise ValueError("no hub")

    @cache
    def ports(hub):
        row, depth, reach = layers(g, hub, 2*k+5)
        table = {}
        for code in range(1, k+1):
            i = 2*code-1
            if i >= len(row):
                break
            picked = {x for x in row[i] if reach[x] >= i+6
                      and any(depth[w] == i+1 and reach[w] == i+5 for w in g[x])}
            if not picked:
                continue
            for j in range(i-1, 0, -1):
                picked = row[j] & union(g, picked)
            table[code] = one(picked)
        need(len(table) == 3 and set(table.values()) == g[hub])
        return table

    return root, advance, near, ports


def recoveries(g, f):
    row, _, reach = layers(g, f, 8)
    for d, layer in enumerate(row[:3]):
        choices = {x for x in layer if reach[x] >= d+6}
        if len(choices) == 1:
            yield d, one(choices)


def profiles():
    graphs = starts = eligible = ties = 0
    for q, j in ((1, 0), (2, 0), (2, 1), (8, 4), (13, 12)):
        g, (c,) = make(q, [j], [0], [0], seed=20+graphs)
        root, advance, near, ports = layer_tests(g, q)
        assert set(ports(c.x)) == {1, 2, 3}
        assert set(ports(c.y)) == {4, 5, 6+j}
        for (s, i), path in c.units.items():
            hub = c.x if s <= 3 else c.y
            if i == 1:
                assert ports(hub)[s] == path[0][0]
            for chain in (path, path[::-1]):
                p, r = chain[0][0], chain[-1][0]
                assert near(p) == hub and root(p) == chain[1][0]
                assert advance(advance(r, p), p) == r
                groups = detour(g, p, root(p), r, 1+(i == s))
                assert groups == list(map(set, chain))
                for d in range(2+(s == i)):
                    for f in chain[d]:
                        if f in c.eligible:
                            assert (d, p) in set(recoveries(g, f))
                            eligible += 1
                if s != i:
                    for f in chain[2]:
                        row, _, reach = layers(g, f, 8)
                        assert {x for x in row[2] if reach[x] >= 8} == {p, chain[-2][0]}
                        ties += 1
        graphs += 1
        starts += len(g)
        eligible += 1  # the X hub
        print("alphabet", q, "letter", j, "size", len(g), "eligible", len(c.eligible))
    assert eligible*2 == starts
    print("graphs", graphs, "eligible", eligible, "tied short interiors", ties)


if __name__ == "__main__":
    profiles()
