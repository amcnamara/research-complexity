"""Small controls for the actual mesh, adapted from bit-fixed-depth/check_wider."""
from blocks import BlockGrid, bits, moves
from check_wider import patches, word
from layout import description
from checks import Probe
from check_layout import value, explicit, row
from check_print import template, verify


def traces(h, rows, data):
    m = h.m
    s, p, table = {}, {}, {}
    for x in range(1 << m):
        vals = h.fill(data, bits(x, m)[::-1])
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
        if q < 300:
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


def mixed(c0, c1, h1):
    # Third bit distinguishes the two components, second bit is the phase.
    return [row((2,), lambda z: c1 if z else c0), row((), lambda: 1),
            row((2,), lambda z: z), row((2,), lambda z: h1 if z else 0),
            row((), lambda: 0), row((2,), lambda z: z)]


def run(m, examples):
    grid = BlockGrid(m)
    costs = grid.costs()
    assert costs['depth'] <= 64
    header, body = template(grid)
    assert len(header) + grid.n + len(body) == costs['bits']
    print("width", m, "tape", grid.trace.length, "ell", grid.m, costs)
    for rows in examples:
        data = description(m, 2, rows)
        verify(grid, data, header + ''.join(map(str, data)) + body)
        count, base, signs = check_moves(grid.trace, rows, data)
        pts = patches(grid, data, base, signs)
        right = sum(s for i, s in signs.items() if i >> (m-1))
        assert sum(signs.values()) == 1
        print("states", count, "points", pts, "signs", [v for v in signs.values() if v],
              "right", right)


if __name__ == "__main__":
    run(1, [[row((0,), f), row((), lambda: 0)] for f in (lambda x: 1, lambda x: 1-x)])
    run(2, [explicit(2, edges) for edges in (
        [(0, 1), (2, 3)], [(0, 3), (1, 2), (2, 1)], [(0, 1), (1, 2)])])
    run(3, [mixed(*c) for c in ((0, 0, 1), (1, 1, 0), (0, 0, 0), (1, 1, 1))])
