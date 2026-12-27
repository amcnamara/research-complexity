"""Finite controls on the actual ambient unary terms of compiler.py.

Nonempty adjacency sets are explicit. The only lazy set is the entire domain,
including each of the implicit isolates. No tags or labels reach the formula.
"""
from itertools import combinations
from random import Random
from compiler import Capped, Tiles, stationary, moving
from fixtures import build


def trace(p, n, edges, v, stop=None):
    assert 0 <= v < n
    all_points = range(n)
    out = []
    for i, (op, *args) in enumerate(p.m.nodes):
        if args:
            a = out[args[0]]
        if len(args) == 2:
            b = out[args[1]]
        if op == "all":
            s = all_points
        elif op == "first":
            s = {v}
        elif op == "and":
            s = b if a is all_points else a if b is all_points else a & b
        elif op == "or":
            s = all_points if a is all_points or b is all_points else a | b
        elif op == "except":
            if b is all_points:
                s = set()
            else:
                assert a is not all_points
                s = a - b
        elif op in ("near", "ball"):
            if a is all_points:
                s = set(edges) if op == "near" else all_points
            else:
                s = set(a) if op == "ball" else set()
                for j in a:
                    s.update(edges.get(j, ()))
        elif op in ("every", "covers"):
            s = all_points
            for j in a:
                part = edges.get(j, set())
                if op == "covers":
                    part = part | {j}
                s = part if s is all_points else s & part
                if not s:
                    break
        elif op == "some":
            s = all_points if a else set()
        else:
            assert op == "one"
            s = all_points if len(a) == 1 else set()
        # Share repeated full sets instead of storing thousands of copies
        # for closed subformulas. Test equality exactly.
        if i > p.active and len(s) == len(out[p.active]) and s == out[p.active]:
            s = out[p.active]
        out.append(s)
        if i == stop:
            break
    return out


def tiny(p):
    rows = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            adj = [set() for _ in range(n)]
            for bit, (u, v) in enumerate(pairs):
                if (mask >> bit) & 1:
                    adj[u].add(v)
                    adj[v].add(u)
            e = {i: s for i, s in enumerate(adj) if s}
            centers = {i for i in e if len(e[i]) == len(e)-1}
            for v in range(n):
                a = trace(p, n, e, v, p.guard)
                assert a[p.hub] == centers
                assert bool(a[p.guard]) == (len(centers) == 1 and v in e.keys()-centers)
                rows += 1
    print("small outer guard rows", rows)


def clone(adj, v):
    adj.append(set(adj[v]))
    for j in adj[-1]:
        adj[j].add(len(adj)-1)


def wrap(adj, n, seed):
    w = len(adj)
    labels = Random(seed).sample(range(n), w+1)
    h = labels[-1]
    e = {labels[i]: {labels[j] for j in row} | {h} for i, row in enumerate(adj)}
    e[h] = set(labels[:-1])
    assert all(row and i not in row and all(i in e[j] for j in row)
               for i, row in e.items())
    return e, labels


def sample(p, levels, seed, choice=None, change=None, exhaustive=False, n=None):
    inner = p.inner
    adj, names = build(inner.layout, levels, choice, seed)
    if change == "word":
        clone(adj, names["A", 2, 0])
    if change == "clone":
        clone(adj, names["M", 2])
        names["clone"] = len(adj)-1
    if change == "detach":
        i, j = (names[r, 2] for r in ("I", "M"))
        adj[i].remove(j)
        adj[j].remove(i)
    d, w = inner.layout.d, len(adj)
    if n is None:
        n = w*w
    e, labels = wrap(adj, n, seed+1)
    h = labels[-1]
    assert max(map(len, e.values())) == w
    idle = next((x for x in range(n) if x not in e), None)
    keys = [("arm", r, step) for r in range(3, d+3) for step in (1, 2)]
    fixed = {names[k] for k in keys}
    pairs = [[names[r, j] for r in ("I", "M")] for j in range(1, levels+1)]
    look = fixed | {i for pair in pairs for i in pair} | {names["center"]}
    if change in ("clone", "word"):
        look.add(w-1)
    if exhaustive:
        look = set(range(w))
    yes = set()
    for i in sorted(look):
        v = labels[i]
        vals = trace(p, n, e, v)
        assert vals[p.hub] == {h}
        assert vals[p.active] == e[h]
        assert vals[p.mapping[inner.parse]] == e[h]
        if vals[p.root]:
            assert vals[p.root] == {v}
            yes.add(i)
        if i in (names["center"], pairs[0][0], pairs[-1][1]):
            # Compare *every* mapped subterm with the independent bit-set
            # evaluator on the original induced graph at this start.
            local = inner.m.read(adj, i)
            images = {}
            for bits, j in zip(local, p.mapping, strict=True):
                if bits not in images:
                    rest, points = bits, set()
                    while rest:
                        low = rest & -rest
                        points.add(labels[low.bit_length()-1])
                        rest -= low
                    images[bits] = points
                assert vals[j] == images[bits]
        del vals
    for v in (idle, h):
        if v is not None:
            assert not trace(p, n, e, v)[p.root]
    flags = []
    for i, j in pairs:
        assert (i in yes) == (j in yes)
        flags.append(int(i in yes))
    assert fixed <= yes <= fixed | {i for pair in pairs for i in pair}
    print("core, n, checked active starts, paired votes, observed yes, L",
          w, n, len(look), flags, len(yes), n.bit_length())
    return flags, len(yes), e, labels


def counterfeits(p, e, labels, n):
    a, b = sorted(set(range(len(e)+2))-e.keys())[:2]
    twin = {v: nb | {a} for v, nb in e.items()}
    twin[a] = set(e)
    split = {**e, a: {b}, b: {a}}
    for g, want in ((split, set()), (twin, {a, labels[-1]})):
        for v in (a, labels[0], labels[-1]):
            vals = trace(p, n, g, v)
            assert vals[p.hub] == want and not vals[p.root]
    star = {0: {1, 2, 3}, 1: {0}, 2: {0}, 3: {0}}
    for v in range(5):
        vals = trace(p, 9, star, v)
        assert vals[p.hub] == {0} and not vals[p.root]
    print("split, twin and star controls passed")


def main():
    p = Capped(stationary())
    tiny(p)
    lo, hi = 511**2, 512**2-1
    flags, b, e, lab = sample(p, 2, 5, exhaustive=True)
    assert flags == [1, 1] and b == 18
    counterfeits(p, e, lab, lo)
    for n in (lo-1, lo, hi, hi+1):
        result = sample(p, 2, n, n=n)
        votes, deg = result[1], max(map(len, result[2].values()))
        assert (deg**2 <= n) == (n >= lo)
        assert (min(votes, n-votes) >= n.bit_length()) == (n <= hi)
    assert sample(p, 2, 7, change="word")[:2] == ([1, 1], 18)
    assert sample(p, 2, 8, change="clone")[:2] == ([1, 0], 16)
    assert sample(p, 3, 9)[:2] == ([1, 1, 0], 18)
    assert not sample(p, 4, 10, change="detach")[0][1]
    reject = Capped(Tiles(0, "R", "A", [0], [("R", 0, 0, 0, "R")]))
    size = 2**(reject.inner.layout.d+2)
    flags, b, e, _ = sample(reject, 2, 11, n=size)
    assert flags == [1, 0] and min(b, size-b) >= size.bit_length()
    assert max(map(len, e.values()))**2 > size
    q = Capped(moving())
    assert sample(q, 2, 12)[0] == [1, 0]
    assert sample(q, 4, 13)[0] == [1]*4
    assert sample(q, 4, 14, {0: 1})[0] == [1, 1, 1, 0]


if __name__ == "__main__":
    main()
