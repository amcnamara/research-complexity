"""Rebuild support representatives, then check projection and the slot budget."""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sn-exterior"))
from exterior import Positive, forced, repeated
from templates import candidate
from compiler import supports, Table, grid, GridFailure


# A proof is (gate, tagged child arcs). The hole path is listed separately.
def examples(c, root):
    inside = {0: {}, 1: {0: (1, ())}}
    for v in range(2, c.n + 2):
        inside[v] = {1 << (v-2): (v, ())}
    for v, (op, a, b) in c.gates.items():
        left, right = inside[a], inside[b]
        if op == "&":
            inside[v] = {p | q: (v, ((0, left[p]), (1, right[q])))
                         for p, q in product(left, right)}
        else:
            inside[v] = {p: (v, ((d, t),))
                         for d, child in enumerate([left, right]) for p, t in child.items()}
    outside = {v: {} for v in inside}
    outside[root][0] = ()
    for v in reversed(c.gates):
        op, a, b = c.gates[v]
        for d, target, other in ((0, a, b), (1, b, a)):
            opts = inside[other] if op == "&" else {0: None}
            for x, path in outside[v].items():
                for e, t in opts.items():
                    outside[target].setdefault(x | e, path + ((v, d, t),))
    raw, ex = supports(c, root)
    assert all(set(p) == raw[v] for v, p in inside.items())
    assert all(set(p) == ex[v] for v, p in outside.items())
    return raw, ex, outside


def union(it):
    z = 0
    for t in it:
        z |= t
    return z


def label(v):
    assert v > 0
    return 0 if v == 1 else 1 << (v-2)


@cache
def supp(t):
    v, kids = t
    return union(supp(p) for _, p in kids) if kids else label(v)


def gather(path):
    parts = {}
    def visit(t):
        v, kids = t
        seen = parts.setdefault(v, set())
        if t not in seen:
            seen.add(t)
            for _, child in kids:
                visit(child)
    for _, _, t in path:
        if t:
            visit(t)
    return parts


def compress(path, col, width, stats):
    wanted = col(union(supp(t) for _, _, t in path if t))
    for v in sorted(gather(path), reverse=True):
        fillings = gather(path).get(v, set())
        if len(fillings) <= 1:
            continue
        @cache
        def rest(t):
            i, kids = t
            if i == v:
                return 0
            return union(rest(p) for _, p in kids) if kids else label(i)
        base = union(rest(t) for _, _, t in path if t)
        remaining = sorted(fillings)
        for t in sorted(fillings):
            if len(remaining) == 1:
                break
            if col(base | union(supp(p) for p in remaining if p != t)) == wanted:
                remaining.remove(t)
        assert len(remaining) <= 3*width
        if len(remaining) > 1:
            assert all(col(base | union(supp(q) for q in remaining if q != t)) > wanted
                       for t in remaining)
        stats["pruned"] += len(fillings) - len(remaining)
        @cache
        def change(t):
            i, kids = t
            if i == v:
                return t if t in remaining else remaining[0]
            return (i, tuple((d, change(p)) for d, p in kids))
        path = tuple((u, d, change(t) if t else None) for u, d, t in path)
    assert col(union(supp(t) for _, _, t in path if t)) == wanted
    return path


def rebuild(c, path, width, stats):
    parts = gather(path)
    # Each key has a separate role and port, even for equal children.
    uses = {v: {} for v in parts}
    for v, ts in parts.items():
        for t in ts:
            for d, p in t[1]:
                uses[p[0]].setdefault((v, d, False), set()).add(p)
    for v, d, p in path:
        if p:
            uses[p[0]][(v, 1-d, True)] = {p}
    asks, slots = {}, {}
    price = leaves = total = 0
    for v, ts in sorted(parts.items()):
        if v not in c.gates:
            new = [(v, ())]
            leaves += 1
        else:
            op, a, b = c.gates[v]
            x, y = [sorted(asks.get((v, d, False), [])) for d in (0, 1)]
            if op == "|":
                new = [(v, ((d, slots[child][j]),))
                       for d, child, indices in [(0,a,x), (1,b,y)] for j in indices]
            else:
                price += min(len(x), len(y))
                stats["one_fixed"] += abs(len(x)-len(y))
                new = [(v, ((0, slots[a][x[i] if i < len(x) else x[0]]),
                            (1, slots[b][y[i] if i < len(y) else y[0]])))
                       for i in range(max(len(x), len(y)))]
        assert 0 < len(new) <= len(ts) <= 3*width
        total += len(new)
        slots[v] = new
        stats["max_slots"] = max(stats["max_slots"], len(new))
        remap = {p: i % len(new) for i, p in enumerate(sorted(ts))}
        available = set(range(len(new)))
        for key, needed in sorted(uses[v].items()):
            requested = {remap[p] for p in needed}
            chosen = requested & available
            asks[key] = chosen or {min(requested)}
            available -= chosen
        assert not available
    newpath = tuple((v, d, slots[p[0]][next(iter(asks[v, 1-d, True]))] if p else None)
                    for v, d, p in path)
    assert union(supp(p) for _, _, p in path if p) == union(supp(p) for _, _, p in newpath if p)
    assert sum(map(len, asks.values())) <= total + len(asks)
    assert price <= leaves + len(asks) <= leaves + 3*len(c.gates)
    stats.update(contexts=1, full_pairs=price)
    return newpath


def exercise(case, stats, verify=None):
    c, root, keep, left, right, miss, cols = case
    inside, outside, paths = examples(c, root)
    tables = {v: Table(inside[v], outside[v], keep, v in cols) for v in inside}
    width = max(1, *(len(t.keys) for t in tables.values()))
    for v, t in tables.items():
        if not t.columns:
            continue
        for a in t.c:
            path = paths[v][a]
            cut = compress(path, lambda x: t.cols[x], width, stats)
            made = rebuild(c, cut, width, stats)
            assert t.cols[union(supp(p) for _, _, p in made if p)] == t.cols[a]
            if verify:
                verify(case, tables, v, a, made, stats)
    stats["circuits"] += 1
    supp.cache_clear()


def stress(depth):
    c = Positive(9)
    v = c.fold("|", range(2, 10))
    for _ in range(depth):
        v = c.add("&", v, v)
    z = c.add("&", 10, v)
    root = c.add("|", z, c.add("&", v, 10))
    return c, root, lambda x: x.bit_count() < 9, v, v, -1, set(c.gates)


def all_cases(verify=None):
    rng = Random(261226)
    for style in ("forced", "apart", "same", "nested", "stress"):
        stats = Counter()
        if style == "forced":
            cases = [forced("essential"), forced("redundant"), repeated()]
        elif style == "stress":
            cases = [stress(i) for i in range(1, 7)]
        else:
            cases = [candidate(rng, style, i) for i in range(300)]
        for case in cases:
            if case:
                exercise(case, stats, verify)
        print(style, dict(stats))


if __name__ == "__main__":
    all_cases()
