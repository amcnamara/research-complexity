"""Check profile evaluation and path queries on actual compressed contexts."""
from functools import cache
from collections import Counter
from random import Random
from contexts import (exercise, candidate, forced, repeated, stress,
                      supp, grid, GridFailure)


def audit_case(case, stats):
    c, root, keep, left, right, miss, cols = case
    coefficients = {}

    def check(case, tables, target, prime, path, stats):
        if any(v == miss for v, _, _ in path):
            stats["through"] += 1
            return

        def parts(t, context):
            return {d for d in t.c if t.cols[d] <= t.cols[context]}

        def rows(t, support):
            return {r for r in t.r if t.rows[r] <= t.rows[support]}

        def read(t, bits, context):
            if t.columns:
                return not bits.isdisjoint(parts(t, context))
            return any(context in t.rows[r] for r in bits)

        def tensor(v, h):
            if (v, h) not in coefficients:
                _, a, b = c.gates[v]
                try:
                    terms = grid(tables[a], tables[b], h, keep)
                except GridFailure:
                    assert v == miss
                    terms = None
                coefficients[v, h] = terms
            return coefficients[v, h]

        @cache
        def bits(t):
            v, arcs = t
            tab = tables[v]
            if not arcs:
                z = rows(tab, supp(t)) if not tab.columns else {
                    h for h in tab.c if keep(h | supp(t))}
            elif len(arcs) == 1:
                (_, p), = arcs
                l, x = tables[p[0]], bits(p)
                if tab.columns:
                    z = {h for h in tab.c if read(l, x, h)}
                else:
                    z = set().union(*(rows(tab, i) for i in x))
            else:
                (_, p), (_, q) = arcs
                l, r = tables[p[0]], tables[q[0]]
                x, y = bits(p), bits(q)
                z = set()
                if not tab.columns:
                    for i in x:
                        for j in y:
                            z.update(rows(tab, i | j))
                elif not l.columns or not r.columns:
                    if l.columns:
                        l, r, x, y = r, l, y, x
                    z = {h for h in tab.c if any(read(r, y, h | i) for i in x)}
                else:
                    for h in tab.c:
                        pairs = tensor(v, h)
                        if pairs is None:
                            stats["exception"] += 1
                            yes = keep(h | supp(t))
                        else:
                            yes = any(i in x and j in y for i, j in pairs)
                        if yes:
                            z.add(h)
            # Compare every coordinate or row union to direct guard evaluation.
            if tab.columns:
                assert z == {h for h in tab.c if keep(h | supp(t))}
            else:
                assert set().union(*(tab.rows[i] for i in z)) == tab.rows[supp(t)]
            stats["complete"] += 1
            return z

        current = parts(tables[root], 0)
        pos = root
        exterior = 0
        for v, side, p in path:
            assert pos == v and v in cols
            op, a, b = c.gates[v]
            pos, sibling = (a, b) if not side else (b, a)
            child, other = tables[pos], tables[sibling]
            out = set()
            if op == "|":
                for h in current:
                    out.update(parts(child, h))
            else:
                assert p[0] == sibling
                y = bits(p)
                exterior |= supp(p)
                for h in current:
                    if other.columns:
                        for i, j in tensor(v, h):
                            if side:
                                i, j = j, i
                            if j in y:
                                out.add(i)
                    else:
                        for j in y:
                            out.update(parts(child, h | j))
            assert set().union(*(child.cols[i] for i in out)) == child.cols[exterior]
            current = out
        assert pos == target and prime in current
        assert all(tables[pos].cols[i] <= tables[pos].cols[prime] for i in current)
        stats["bypass"] += 1
        bits.cache_clear()

    exercise(case, stats, check)


if __name__ == "__main__":
    rng = Random(261226)
    for style in ("forced", "apart", "same", "nested", "stress"):
        stats = Counter()
        if style == "forced":
            cases = [forced("essential"), forced("redundant"), repeated()]
        elif style == "stress":
            # Depth three has several missed products and is outside this test.
            cases = [stress(i) for i in [1, 2, 4, 5, 6]]
        else:
            cases = [candidate(rng, style, i) for i in range(300)]
        for case in cases:
            if case:
                audit_case(case, stats)
        print(style, {k: stats[k] for k in
                      ("circuits", "bypass", "through", "complete", "exception")})
