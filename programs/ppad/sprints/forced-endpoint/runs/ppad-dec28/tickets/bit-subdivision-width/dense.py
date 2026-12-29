"""Print and check the two dense families. Coordinates q,t,b are low bits.
A symbol is (old direction, record, clause, bit), with clause 2 the table."""
from collections import Counter
from itertools import combinations, permutations, product


def const(x, w):
    return tuple(x >> j & 1 for j in range(w))


def table(i, j, fun):
    if i > j:
        return table(j, i, lambda y, x: fun(x, y))
    assert i < j
    return (i, j, tuple(fun(k & 1, k >> 1) for k in range(4)))


def old(perm):
    rows = {}
    for d in range(2):
        rows[d, 0] = table(0, 1, lambda q, t: t & (1-q))
        rows[d, 1] = table(0, 1, lambda q, t: t)
        rows[d, 2] = table(1, 2, (lambda t, b: (1-t) | b) if d == 0
                           else (lambda t, b: t & b))
        for i, j in enumerate(perm, 3):
            rows[d, i] = table(1, j, lambda t, x: t & x)
    return rows


def symbols(rows, ell):
    return {(d, i, j, k): bit for (d, i), (a, b, c) in rows.items()
            for j, field in enumerate((const(a, ell), const(b, ell), c))
            for k, bit in enumerate(field)}


def print_maps(m, small, inp):
    ell = (m-1).bit_length()
    z = list(range(m, m+4))
    h, p = m+4, m+6
    tag = m+7
    core = tag + 2*small
    events = [table(i, j, lambda x, y: x & y) for i, j in combinations(z, 2)]
    events.append(table(p, 1, lambda u, t: u & (1-t)))
    if small:
        events.append(table(p, 2, lambda u, b: u & (1-b)))
    dummy = core + 3*len(events)
    load = dummy + m + 3
    n = load + 8
    assert n == 2*m+39+5*small
    w = (n-1).bit_length()

    def wire(d, i, j):
        return tuple((d, i, j, k) for k in range(ell)) + (0,)*(w-ell)

    def original(d, i, use):
        c = tuple((d, i, 2, k) for k in range(4)) if use else (0,)*4
        return (wire(d, i, 0), wire(d, i, 1), c)

    def fixed(row):
        i, j, c = row
        return (const(i, w), const(j, w), c)

    def copy(i):
        return fixed(table(i, 0, lambda x, y: x))

    def pair(i, j):
        return fixed(table(i, j, lambda x, y: x | y))

    maps = []
    uses = Counter()
    coefficients = [(d, i, 2, j) for d in range(2) for i in range(3) for j in range(4)]
    for d in range(2):
        rows = [pair(*z[2*d:2*d+2]), pair(h, h+1),
                fixed(table(1, 2, (lambda t, b: (1-t) | b) if d == 0
                            else (lambda t, b: t & b)))]
        rows += [original(d, i, True) for i in range(3, m)]
        shifted = z[1:]+z[:1] if d else z[-1:]+z[:-1]
        rows += [copy(i) for i in shifted]
        rows += [pair(*shifted[i:i+2]) for i in (0, 2)]
        trigger = (tag+d) if small else (z[0] if d else z[3])
        rows.append(fixed(table(p, trigger, lambda x, y: x ^ y)))
        if small:
            rows += [fixed(table(2, shifted[i], lambda x, y: x & y)) for i in (3, 0)]
        for e in events:
            y = len(rows)
            rows += [fixed(e), fixed(table(y, y+2, lambda a, c: a & (1-c))), copy(y+1)]
        assert len(rows) == dummy
        rows += [original(1-d, i, False) for i in range(m)]
        rows += [original(d, i, False) for i in range(3)]
        for k in range(0, 24, 3):
            c = (0,)*4 if d else (0, *coefficients[k:k+3])
            rows.append(fixed((dummy, dummy+1, c)))
        assert len(rows) == n and sum(len(x) for row in rows for x in row) == n*(2*w+4)
        seen = Counter(x for row in rows for field in row for x in field if type(x) is tuple)
        assert all(seen[x] == 1 for x in inp if x[2] != 2)
        uses.update(seen)

        def read(field):
            return tuple(x if type(x) is int else inp[x] for x in field)

        def name(field):
            return sum(b << j for j, b in enumerate(read(field)))

        decoded = [(name(a), name(b), read(c)) for a, b, c in rows]
        assert all(0 <= i < j < n for i, j, _ in decoded)
        maps.append(decoded)
    assert uses == Counter({x: 1 if x[2] == 2 else 2 for x in inp})
    return maps, core


def evaluate(rows, x):
    return sum(c[(x >> a & 1) + 2*(x >> b & 1)] << i
               for i, (a, b, c) in enumerate(rows))


def expected(m, perm, small):
    # Generate complete cycles independently in time order, starting at blue.
    edges = {0: 4}
    hubs = {x: x for x in range(1 << m) if not x & 2}
    for b, payload in product((0, 1), range(1 << (m-3))):
        a = (payload << 3) | (b << 2) | 2
        r = sum((a >> j & 1) << i for i, j in enumerate(perm, 3)) | (b << 2) | 3
        interval = 4 if small and not b else 8
        cycle = []
        for k in range(interval):
            i = k % 4
            q = int(i in (1, 2))
            x = ((r if k % 2 else a) & ~1) | q
            x |= (1 << (m+i)) | (1 << (m+4+i//2)) | ((k//4) << (m+6))
            if small and b and i in (3, 0):
                x |= 1 << (m+7+int(i == 0))
            cycle.append(x)
        hubs[a], hubs[r] = cycle[0], cycle[interval-3]
        for x, y in zip(cycle, cycle[1:]+cycle[:1]):
            assert x not in edges
            edges[x] = y
    assert len(set(hubs.values())) == len(hubs) == 1 << m
    assert all(x == y % (1 << m) for x, y in hubs.items())
    heads = set(edges.values())
    assert len(heads) == len(edges)
    for x, y in hubs.items():
        assert (y in edges) == (x == 0 or bool(x & 2))
        assert (y in heads) == (x == 4 or bool(x & 2))
    return edges, hubs


def check(perm, small):
    m = len(perm)+3
    before = old(perm)
    f, g = [[before[d, i] for i in range(m)] for d in range(2)]
    (F, G), core = print_maps(m, small, symbols(before, (m-1).bit_length()))
    assert evaluate(G, 0) == 0 and evaluate(F, 0) == 4
    edges, hubs = expected(m, perm, small)
    assert {x: y for x in range(1 << m)
            if evaluate(g, y := evaluate(f, x)) == x} == {
                x: (4 if not x else next_hub(y, edges, hubs))
                for x, y in hubs.items() if y in edges}
    # The guard and dummy calculations force the entire high part to zero.
    # Enumerate the rest, including arbitrary z, h, q, t, b, p and tag bits.
    got = {}
    for x in range(1 << core):
        y = evaluate(F, x)
        if evaluate(G, y) == x:
            assert y < 1 << core
            got[x] = y
    assert got == edges
    legs = [(x, y) for x, y in edges.items() if (x ^ y) & 1]
    assert len({z for pair in legs for z in pair}) == 2*len(legs)
    d = (1 << (m-1)) - small*(1 << (m-3))
    assert Counter(x & 1 for x, y in legs) == {0: d, 1: d}
    return 1 << core, len(edges)


def next_hub(y, edges, hubs):
    back = {b: a for a, b in hubs.items()}
    for i in range(5):
        y = edges[y]
        if y in back:
            return back[y]
    raise AssertionError("missing hub")


def run():
    # Check the guard on both endpoints, independently varying both events.
    def update(e, x):
        y, u, v = x
        return e, y & (1-v), u
    zeros = (0, 0, 0)
    for e, h in product((0, 1), repeat=2):
        for x, y in product(product((0, 1), repeat=3), repeat=2):
            assert (update(e, x) == y and update(h, y) == x) == (
                e == h == 0 and x == y == zeros)
    print('guard pairs', 256)
    for small in (0, 1):
        count = words = pairs = 0
        for m in range(3, 8):
            for perm in permutations(range(3, m)):
                if all(perm[j-3] == i for i, j in enumerate(perm, 3)):
                    w, e = check(perm, small)
                    words += w
                    pairs += e
                    count += 1
        print('smaller offset' if small else 'primary', count, words, pairs)


if __name__ == '__main__':
    run()
