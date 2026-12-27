"""Audit failure.md and width.md, including all pairs in the merged rectangles."""
from collections import Counter, defaultdict
from itertools import product, combinations
from functools import cache

from verify import BITS, LETTERS, STAR, Game, cell

stats = Counter()


def fill(g, v, t):
    forced = g.rule[v][t]
    return t if forced is None else forced


def private(g, x, v):
    t = fill(g, v, g.read(x, v))
    if t is False:
        return None
    z = list(x)
    for j, e in enumerate(g.inc[v]):
        z[e] = t[j]
    return tuple(z)


def update(g, w, v):
    invalid = any(fill(g, v, a) is False for a in w[v])
    nonempty = bool(w[v])
    out = list(w)
    out[v] = {fill(g, v, a) for a in w[v] if fill(g, v, a) is not False}
    for i, e in enumerate(g.inc[v]):
        u = sum(g.edges[e]) - v
        j = g.index[u][e]
        out[u] = set()
        for a, b in product(w[v], w[u]):
            t = fill(g, v, a)
            if t is not False and a[i] == b[j]:
                out[u].add(b[:j] + (t[i],) + b[j+1:])
    return invalid, nonempty, out


def stable(g, x):
    return all((t := g.read(x, v)).count(STAR) != 1 and g.rule[v][t] is not False
               for v in g.V)


def audit_visits(g):
    words = list(product(LETTERS, repeat=len(g.E)))
    cols = {x: g.column(x) for x in words}
    for x in words:
        for v in g.V:
            target = private(g, x, v)
            reject, nonempty, below = update(g, cols[x], v)
            accept, present, above = update(g, g.row(x), v)
            assert not reject and present
            if target is None:
                assert not nonempty and accept
            else:
                assert not accept
                assert all(s <= t for s, t in zip(below, cols[target]))
                assert all(s <= t for s, t in zip(g.row(target), above))
            stats["single visits per side"] += 1
        # Run (15) with independent positive and negative private witnesses.
        for pos in (True, False):
            cur, w = x, (g.row(x) if pos else cols[x])
            for v in list(g.V) * (len(g.E) + 1):
                result, c, w = update(g, w, v)
                cur = private(g, cur, v)
                if result or not c:
                    assert result == pos
                    stats["early stops"] += 1
                    break
                assert cur is not None
            else:
                assert stable(g, cur)
                for e, (u, _) in enumerate(g.edges):
                    marginal = {t[g.index[u][e]] for t in w[u]}
                    if pos:
                        assert cur[e] in marginal
                    else:
                        assert all(cell(a, cur[e]) is not None for a in marginal)
                stats["final marginal tests"] += 1
    for y in filter(lambda a: stable(g, a), words):
        for v in g.V:
            for t in g.tuples[v]:
                if t.count(STAR) == 1 or g.rule[v][t] is False:
                    continue
                if all(cell(a, b) is not None for a, b in zip(t, g.read(y,v))):
                    assert t in cols[y][v]
        stats["edge-to-star negative tests"] += 1


def cuts(g, x):
    # All residual components and the charge left by the fixed edges.
    r = list(g.c)
    unknown = set()
    for e, (u, v) in enumerate(g.edges):
        if x[e] == STAR:
            unknown.add(e)
        else:
            r[u] ^= x[e]
            r[v] ^= x[e]
    todo = set(g.V)
    while todo:
        comp = {min(todo)}
        while True:
            new = comp | {v for u in comp for e in g.inc[u] if e in unknown for v in g.edges[e]}
            if new == comp:
                break
            comp = new
        todo -= comp
        if sum(r[i] for i in comp) % 2:
            yield frozenset(comp), tuple(r), unknown


def private_tree(g, x):
    """Choose a canonical minimum-width tree of the first odd component."""
    root, r, unknown = next(cuts(g, x))
    fixed = {e for i in root for e in g.inc[i] if e not in unknown}
    # Verify the short description of this component reconstructs the shore.
    seen = {min(root)}
    for _ in g.V:
        seen |= {v for u in seen for e in g.inc[u] if e not in fixed for v in g.edges[e]}
    assert seen == root

    @cache
    def boundary(S):
        return tuple(sorted(e for e in unknown if sum(v in S for v in g.edges[e]) == 1))

    @cache
    def best(S):
        if len(S) == 1:
            return len(boundary(S)), None
        first, *rest = sorted(S)
        ans = None
        for size in range(len(rest) + 1):
            for extra in combinations(rest, size):
                L = frozenset((first,) + extra)
                if L == S:
                    continue
                R = S - L
                cost = max(len(boundary(S)), best(L)[0], best(R)[0])
                if ans is None or cost < ans[0]:
                    ans = cost, (L, R)
        return ans

    w = best(root)[0]
    a = sum(sum(e in unknown for e in g.inc[v]) == 3 for v in root)
    assert w <= a//2 + 4
    assert len(fixed) <= len(root) - a
    stats["private trees"] += 1
    todo = [root]
    while todo:
        S = todo.pop()
        children = best(S)[1]
        if children:
            todo.extend(children)
        cut = boundary(S)
        for z in product(BITS, repeat=len(cut)):
            if (sum(z) + sum(r[v] for v in S)) % 2:
                key = len(S), tuple(zip(cut,z))
                yield key, (S, children, r, boundary)


def audit_states(g):
    domain = [x for x in product(LETTERS, repeat=len(g.E)) if stable(g, x)]
    rows = defaultdict(dict)
    for x in domain:
        for state, witness in private_tree(g, x):
            rows[state].setdefault(x, witness)
    parents = defaultdict(set)
    for state, entries in rows.items():
        size, L = state
        ys = [y for y in domain if all(y[e] == z for e, z in L)]
        stats["public states"] += 1
        if len({s for (s, _, _, _) in entries.values()}) > 1 and ys:
            stats["states with distinct private shores"] += 1
        for x, (S, children, r, boundary) in entries.items():
            for y in ys:
                stats["pairs at public states"] += 1
                if size == 1:
                    v, = S
                    assert any(cell(x[e], y[e]) is None for e in g.inc[v])
                    stats["singleton answers"] += 1
                    continue
                left, right = children
                B = set(boundary(left)) & set(boundary(right))
                if any(y[e] == STAR for e in B):
                    assert any(cell(x[e], y[e]) is None for e in B)
                    stats["interior answers"] += 1
                    continue
                choices = []
                for T in children:
                    vals = tuple((e, y[e]) for e in boundary(T))
                    assert all(b != STAR for e, b in vals)
                    if (sum(r[v] for v in T) + sum(b for e, b in vals)) % 2:
                        choices.append((len(T), vals))
                dest, = choices
                assert dest[0] < size and x in rows[dest]
                assert all(y[e] == z for e, z in dest[1])
                parents[dest].add(state)
                stats["state transitions"] += 1
    stats["destinations with distinct parent states"] += sum(len(s) > 1 for s in parents.values())
    for x, y in product(domain, repeat=2):
        assert any(cell(a,b) is None for a,b in zip(x,y))
        for v in g.V:
            bits = tuple(map(cell, g.read(x,v), g.read(y,v)))
            assert None in bits or sum(bits) % 2 == g.c[v]
        stats["full reduced pairs"] += 1


def main():
    assert __debug__
    for n in (2, 3, 4):
        for c in product(BITS, repeat=n):
            if sum(c) % 2:
                g = Game(combinations(range(n), 2), c)
                audit_visits(g)
                audit_states(g)
    path = Game([(i,i+1) for i in range(5)], [1,0,0,0,0,0])
    audit_visits(path)
    cubic = Game(product(range(3), range(3,6)), [1,0,0,0,0,0])
    audit_states(cubic)
    assert stats["states with distinct private shores"] and stats["destinations with distinct parent states"]
    for k, v in sorted(stats.items()):
        print(k, v)


if __name__ == "__main__":
    main()
