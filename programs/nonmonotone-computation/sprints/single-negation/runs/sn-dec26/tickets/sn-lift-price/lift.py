"""Check shared cones, substituted probe columns and actual carrier tree cuts.

The two-bit test carrier stands in for the unique verifier output per request.
As in sn-exterior, skip the private always-rejected positive completion.
"""
from collections import Counter
from functools import cache
from random import Random
from contexts import Positive, candidate, forced, repeated, supports, Table, grid, GridFailure
from exterior import compile_marked


def outside_bypass(c, root, miss):
    inside = supports(c, root)[0]
    ex = {v: set() for v in inside}
    ex[root].add(0)
    for v in reversed(c.gates):
        if v == miss:
            continue
        op, a, b = c.gates[v]
        for d, e in [(a,b), (b,a)]:
            ex[d].update(u | q for u in ex[v] for q in (inside[e] if op == "&" else [0]))
    return ex


def price(c, top, keep, types, miss, width):
    parts, outs = supports(c, top)
    tables = {v: Table(parts[v], outs[v], keep, v in types) for v in parts}
    failed = []
    for v, (op, l, r) in c.gates.items():
        assert len(tables[v].keys) <= width
        assert v in types or (l not in types and r not in types)
        if op == "&" and l in types and r in types:
            for h in tables[v].c:
                try:
                    grid(tables[l], tables[r], h, keep)
                except GridFailure:
                    failed.append(v)
    assert failed == [miss]
    return tables


def run(case, stats, do_tag=False):
    base, root, keep, l, r, v, cols = case
    e, er, ep, _, count, T, old, w = compile_marked(base, root, keep, cols, v)
    assert ep
    out = outside_bypass(base, root, v)
    part = {l, r}
    for g in reversed(base.gates):
        if g in part:
            part.update(base.gates[g][1:])
    data = sorted(part & base.gates.keys())
    taps = [(i, t) for i, child in enumerate([l,r]) for t in old[child].c]
    direct = len(taps)
    for g in data:
        if g in cols:
            for h in old[g].c:
                possible = [a for a in out[g] if old[g].cols[a] == old[g].cols[h]]
                if possible:
                    taps.append((g, min(possible)))
                else:
                    stats["via_child"] += 1
    bypass = len(taps) - direct
    n = base.n
    c = Positive(2*n+2+len(taps)+(4 if bypass else 0))
    f0, f1 = 2*n+2, 2*n+3
    tag = f1+1
    wire = {v: v for v in range(n+2)}
    chosen = set()
    for g in data:
        op, a, b = base.gates[g]
        wire[g] = c.add(op, wire[a], wire[b])
        if g in cols:
            chosen.add(wire[g])
    y = [0,1] + list(range(n+2, 2*n+2))
    for op, a, b in e.gates.values():
        y.append(c.add(op, y[a], y[b]))
    start = len(c.gates)
    u = c.fold("&", [wire[l], y[er], f0, 1])
    z = c.add("&", wire[r], f1)
    product = c.add("&", u, z)
    chosen.update(list(c.gates)[start:])
    terms = [product]
    rail = tag + len(taps)
    carrier_nodes = set()
    if bypass:
        start = len(c.gates)
        carrier = c.add("&", c.add("|", rail, rail+1), c.add("|", rail+2, rail+3))
        carrier_nodes.update(list(c.gates)[start:])
    start = len(c.gates)
    for j, (i, _) in enumerate(taps):
        tapped = [u,z][i] if j < direct else wire[i]
        probe = c.add("&", tag+j, tapped)
        terms += [probe if j < direct else c.add("&", probe, carrier), tag+j]
    top = c.fold("|", terms)
    chosen.update(list(c.gates)[start:])

    @cache
    def accept(word):
        x = word & ((1 << n)-1)
        idx = (word >> (tag-2)) & ((1 << len(taps))-1)
        if idx:
            assert idx.bit_count() == 1 and word >> (2*n) & 3 != 3
            i = idx.bit_length()-1
            if word.bit_count() == 1:
                # A bare probe bit is contained in some accepted probe proof.
                return True
            if i >= direct:
                encoded = word >> (rail-2)
                # One successful two-bit certificate per request.
                assert encoded in (5,6,9,10)
                if encoded != (5,6,9,10)[i % 4]:
                    return False
            return keep(x | taps[i][1])
        assert word >> (2*n) == 3
        # On the actual main proof supports use the identity (7) of sn-exterior.
        return keep(T | x)

    cap = max(w, bypass)
    new = price(c, top, accept, chosen, product, cap)
    for g in data:
        if g in cols:
            a, b = old[g], new[wire[g]]
            assert {a.cols[i] for i in a.c} == {b.cols[i] for i in b.c}
            stats["restored"] += len(a.c)
    for j in carrier_nodes:
        assert sum(bool(a) for a in new[j].rows.values()) <= bypass
    if do_tag:
        mode = Positive(c.n+2)
        sel = mode.add("|", c.n+2, c.n+3)
        morph = [0,sel] + [mode.add("&", i, sel) for i in range(2,c.n+2)]
        for op, a, b in c.gates.values():
            morph.append(mode.add(op, morph[a], morph[b]))
        mask = (1 << c.n)-1
        tagged = price(mode, morph[top], lambda z: z >> c.n != 3 and accept(z & mask),
                       {morph[j] for j in chosen}, morph[product], 2*cap)
        assert len(tagged[morph[product]].c) == 1
        stats["tagged"] += 1
    stats.update(cases=1, bypass=bypass, direct=direct, carrier_nodes=len(carrier_nodes))
    accept.cache_clear()


def ambiguous(n):
    # An injective relation between halves has one nonempty prime per row.
    c = Positive(4*n)
    pairs = [c.add("|", 2+2*i, 3+2*i) for i in range(2*n)]
    a = c.fold("&", pairs[:n])
    b = c.fold("&", pairs[n:])
    top = c.add("&", a, b)
    parts, ex = supports(c, top)
    t = Table(parts[a], ex[a], lambda z: z >> (2*n) == z & ((1 << (2*n))-1), False)
    assert len(t.r) == len(t.c) == 2**n


if __name__ == "__main__":
    rng = Random(261226)
    for style in ("forced", "apart", "same", "nested"):
        stats = Counter()
        if style == "forced":
            cases = [forced("essential"), forced("redundant"), repeated()]
        else:
            cases = [candidate(rng, style, i) for i in range(300)]
        for case in cases:
            if case:
                run(case, stats, do_tag=True)
        print(style, dict(stats), flush=True)
    for n in range(1, 9):
        ambiguous(n)
    print("without uniqueness, prime counts through", 2**8)
