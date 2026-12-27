"""Marked cube detours in cubic graphs, without colors or rotations as input."""
from hashlib import sha256
from pathlib import Path
import importlib.util

# Load two different published blocks.py files under distinct names.
def source(folder, digest):
    src = Path(__file__).resolve().parents[1]/folder/"blocks.py"
    assert sha256(src.read_bytes()).hexdigest() == digest
    spec = importlib.util.spec_from_file_location(folder.replace("-", "_"), src)
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


bp = source("logic-symmetry-bipartite", "7a9bef8e7ac5dadfc15868f97ec79316f1ce4e2835e7e972385f1e47ec6dfa3c")
clock = source("logic-clock-cubic", "5671d83eb7043e4c268d8599b525cd1aa0e927dd2a377760c81f6fe47c6d8bd5")
edge, one, need, union, layers = bp.edge, bp.one, bp.need, bp.union, bp.layers


def cost(q):
    return 60*(q+5)+50


def unit(g, length):
    start = len(g)
    g.extend(set() for _ in range(2+8*length))
    p, r = start, start+1
    edge(g, p, r)
    before = p
    cubes = []
    for j in range(length):
        v = list(range(start+2+8*j, start+10+8*j))
        cubes.append(v)
        edge(g, before, v[0])
        for i in range(8):
            for bit in (1, 2, 4):
                if i < i ^ bit and (i, i ^ bit) != (0, 1):
                    edge(g, v[i], v[i ^ bit])
        before = v[1]
    edge(g, before, r)
    return p, r, cubes


def eligible(p, cubes):
    v = cubes[0]
    return {p, *v} if len(cubes) == 2 else {p, v[0], v[2], v[4], v[6]}


def piece(g, prev, z):
    a = g[z]-{prev}
    t = union(g, a)-{z}
    u = union(g, t)-a
    w = one({y for y in u if g[y]-t})
    b = t & g[w]
    c, v, after = one(t-b), one(u-{w}), one(g[w]-t)
    found = {prev, z, c, v, w, after}
    need(len(found) == 6 and not found & (a | b) and not a & b)
    need(g[z] == {prev} | a and g[w] == {after} | b)
    need(g[c] == a | {v} and g[v] == b | {c})
    for i in a:
        need({z, c} <= g[i] and g[i]-{z, c} <= b)
    for j in b:
        need({w, v} <= g[j] and g[j]-{w, v} <= a)
    return {z, c, v, w} | a | b, {z, c} | a, w, after


def candidates(g, row, reach, d):
    choices = {x for x in row[d] if reach[x] >= d+8}
    forward = {y for y in row[d+1] if reach[y] >= d+8 and choices-g[y]} if d+1 < len(row) else set()
    return choices, choices & union(g, forward)


def trials(g, f):
    row, _, reach = layers(g, f, 12)
    for d in range(min(5, len(row))):
        choices, selected = candidates(g, row, reach, d)
        subset = choices if len(choices) == 1 else selected
        if len(subset) == 1:
            yield one(subset)


def profiles():
    for m in (1, 2):
        g = []
        p, r, vs = unit(g, m)
        size = len(g)
        ds = [layers(g, s, size)[1] for s in range(size)]
        depth, diameter = max(ds[p].values()), max(max(d.values()) for d in ds)
        print("copies", m, "depth", depth, "diameter", diameter)
        assert (depth, diameter) == ((4, 4) if m == 1 else (5, 7))
        if m == 2:
            assert ds[vs[0][6]][vs[1][7]] == 7
        rows = [[1, 2, 3, 3, 4, 2]] if m == 1 else [[1, 2, 3, 3, 4, 4], [5, 4, 5, 3, 4, 2]]
        for v, row in zip(vs, rows):
            assert [ds[p][v[i]] for i in (0, 2, 6, 3, 7, 1)] == row
            assert ds[p][v[2]] == ds[p][v[4]] and ds[p][v[3]] == ds[p][v[5]]
        for x, y, boxes in ((p, r, vs), (r, p, [v[1:2]+v[:1]+v[2:] for v in vs[::-1]])):
            prev, z = x, boxes[0][0]
            for box in boxes:
                found, _, prev, z = piece(g, prev, z)
                assert found == set(box)
            assert z == y
        # Complete a 13-unit ring. Its remote closing point is beyond
        # any layer used in this local test.
        prev = r
        for i in range(12):
            x, y, _ = unit(g, 1)
            edge(g, prev, x)
            prev = y
        edge(g, prev, p)
        assert bp.cubic(g) and bp.parts(g) is not None
        ties = []
        for f in sorted(eligible(p, vs)):
            row, dep, reach = layers(g, f, 12)
            d = dep[p]
            assert d <= 4 and dep[r] == d+1
            cand, pick = candidates(g, row, reach, d)
            if len(cand) > 1:
                ties.append((f, d, sorted(cand), sorted(pick)))
            assert (cand if len(cand) == 1 else pick) == {p}
        print("eligible", len(eligible(p, vs)), "ties", ties)


if __name__ == "__main__":
    profiles()
