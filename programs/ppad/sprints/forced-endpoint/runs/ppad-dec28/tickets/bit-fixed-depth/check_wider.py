"""Test the actual generator on prescribed synthetic traces and malformed states."""
from itertools import product
from wider import Trace, Wider, bits, moves, tiles
from layout import description
from checks import Probe
from check_layout import value, explicit, routed, row
from check_print import template, verify


def word(vec):
    return int(''.join(map(str, vec)), 2)


def traces(h, rows, data):
    m = h.m
    s, p, table = {}, {}, {}
    for x in range(1 << m):
        vals = [0, 1]+data+bits(x, m)[::-1]
        for op, src in h.gates:
            args = [vals[i] for i in src]
            vals.append(int({"not": not args[0], "or": any(args), "and": all(args)}[op]))
        s[x] = value(rows[:m], m, x)
        p[x] = value(rows[m:], m, x)
        table[x] = vals
    assert p[0] == 0 and s[0] != 0 and p[s[0]] == 0
    suc = {x: y for x, y in s.items() if p[y] == x and y != x}
    pre = {y: x for x, y in suc.items()}
    for x, vals in table.items():
        assert vals[h.out] == (x in suc) and vals[h.inc] == (x in pre)
        if x in suc:
            assert word(vals[i] for i in h.s) == suc[x]
        if x in pre:
            assert word(vals[i] for i in h.p) == pre[x]
    return {x: vals[h.first:] for x, vals in table.items()}, suc, pre


def sample(h, rows, data):
    t, s, p = traces(h, rows, data)
    q = h.length
    z = [0]*q

    def prefix(x, k):
        return t[x][:k]+z[k:]

    def encode(a, b, k, g):
        return word(a+b+[1]*k+[0]*(2*q-k)+[g])

    base = {x: encode(t[x], z, 0, 1) for x in t}

    def initial(k):
        return encode(prefix(0, k), z, k, 0) if k <= q else base[0]

    def edge(x, k):
        if k == 0:
            return base[x]
        if k > 2*q:
            return base[s[x]]
        return encode(prefix(x, min(q, 2*q-k)), prefix(s[x], min(q, k)), k, 1)

    expected = {}

    def add(v, nxt, prv):
        assert v not in expected
        expected[v] = (nxt, prv)

    def times(a, b):
        if q < 200:
            return range(a, b+1)
        return sorted({k for i in (0, h.m, q//2, q, 2*q-h.m, 2*q)
                       for k in (i-1, i, i+1) if a <= k <= b})

    for k in times(0, q):
        add(initial(k), initial(k+1), initial(k-1) if k else 0)
    for x, b in base.items():
        prior = initial(q) if x == 0 else edge(p[x], 2*q) if x in p else b
        add(b, edge(x, 1) if x in s else b, prior)
        if x in s:
            for k in times(1, 2*q):
                add(edge(x, k), edge(x, k+1), edge(x, k-1))
        # A last trace digit, an inactive B bit and an out-of-order counter bit.
        for pos in (3*q+1, 2*q+1, 1):
            bad = b ^ (1 << pos)
            add(bad, bad, bad)
    if not h.n:
        for x in range(1 << (4*q+1)):
            expected.setdefault(x, (x, x))
    signs = {x: int(x in p)-int(x in s) for x in t if x}
    return expected, base, signs


def check_moves(h, rows, data):
    states, base, signs = sample(h, rows, data)
    width = 4*h.length+1
    g = Probe(h.n+width)
    addr = list(range(h.first, g.start))
    pins = [g.neg(g.neg(i)) for i in range(2, h.first)]
    outputs = moves(g, h, addr, pins)
    assignments = [data+bits(v, width)[::-1] for v in states]
    planes = g.eval(assignments)
    for j, (flag, targets) in enumerate(outputs):
        assert len(targets) == width
        for k, (v, pair) in enumerate(states.items()):
            assert (planes[flag] >> k) & 1 == (v != pair[j])
            assert word((planes[t] >> k) & 1 for t in targets) == pair[j]
    return len(states), base, signs


def decode(x, ell, m):
    return ((x >> (ell+5)) << (m-1)) | ((x >> (ell+4-m)) & ((1 << (m-1))-1))


def patches(grid, data, base, signs):
    ell = grid.m
    a, side = 24 << ell, 64 << ell
    pts = [(0, 0), (a+7, 0), (a+8, 0), (side, 0), (0, side), (a, side-a)]
    for b in [0]+list(base.values()):
        pts.extend((a+16*b+i, 1+16*b+j) for i, j in product(range(17), repeat=2))
    labels = grid.batch(pts, data)
    assert labels[:6] == [1, 1, 2, 2, 0, 0]
    for k, x in enumerate([None]+list(base)):
        hits = []
        start = 6 + 289*k
        for i, j in product(range(16), repeat=2):
            at = start+17*i+j
            square = [labels[at+r] for r in (0, 17, 18, 1)]
            for sign in filter(None, tiles.square(*square, False)):
                assert x and decode(pts[at][0], ell, grid.trace.m) == x
                hits.append(sign)
        assert hits == ([signs[x]] if signs.get(x) else [])
    return len(pts)


def small():
    one = [row((0,), lambda x: 1), row((0,), lambda x: 0)]
    for toy, m, examples in (
            (True, 1, [one]),
            (False, 1, [one, [row((0,), lambda x: 1-x), row((0,), lambda x: 0)]]),
            (False, 2, [explicit(2, edges) for edges in (
                [(0, 1), (2, 3)], [(0, 3), (1, 2), (2, 1)], [(0, 1), (1, 2)])])):
        grid = Wider(m, toy)
        costs = grid.costs()
        assert costs["depth"] <= 64
        print(m, "trace", grid.trace.length, costs)
        if m == 1 and not toy:
            header, body = template(grid)
            assert len(header)+grid.n+len(body) == costs['bits']
        for rows in examples:
            data = [] if toy else description(m, 2, rows)
            total, base, signs = check_moves(grid.trace, rows, data)
            points = patches(grid, data, base, signs)
            if m == 1 and not toy:
                verify(grid, data, header+''.join(map(str, data))+body)
            print("states", total, "points", points, "signs", list(signs.values()))
        del grid
    h, rows = Trace(3), routed(3, 1)
    print(3, "trace", h.length, "states", check_moves(h, rows, description(3, 2, rows))[0])


if __name__ == "__main__":
    small()
