"""Synthetic two-map prints. Every row has two distinct essential inputs.
Little-endian name and vertex bits; the colour has index 0."""
from itertools import product
from random import Random

m, k = 72, 2
q, t, b, r, f, z = range(6)
twin, high = m-2, m-1
sbank, pbank, test, witness, relay, tree = 32, 40, 48, 52, 56, 60
width = 1 << k
ordinary = tuple(range(6, 8)) + tuple(range(16, 24))
relays = tuple(range(relay, relay+width))
data = ordinary + relays
# Two helper squares in each half. Code 0, 1, 2, 3 denotes 0, r, t XOR r, t.
types = {a+i: kind for start in (8, 24)
         for a, square in [(start, (0, 1, 2, 2)), (start+4, (3, 2, 1, 1))]
         for i, kind in enumerate(square)}

# Integer truth vectors. The first argument is the low bit of the entry.
XOR, AND, NOR, OR, A_NOT_B, IMP = 6, 8, 1, 14, 2, 13


def row(i, j, g=XOR):
    assert 0 <= min(i, j) < max(i, j) < m
    if i > j:
        return (j, i, (g & 9) | ((g & 2) << 1) | ((g & 4) >> 1))
    return i, j, g


def build(free=False):
    S = [row(z, high)]*m
    P = S.copy()
    S[t], P[t] = row(t, z), row(t, f, AND)
    S[r], P[r] = row(t, r if free else z, AND), row(r, z)
    S[q], P[q] = row(t, q, A_NOT_B), row(t, b, AND)
    S[b] = row(t, q, IMP)
    S[f], P[f] = row(t, z), row(f, z)
    S[twin] = P[twin] = row(t, z)
    for i in data:
        S[i], P[i] = row(t, twin, NOR), row(z, high, AND)
    for i, kind in types.items():
        S[i] = P[i] = (row(z, high), row(r, z), row(t, r), row(t, z))[kind]
    for a in range(width):
        odd = a.bit_count() % 2
        for shift in (0, width):
            i = sbank+shift+a
            S[i] = P[i] = row(t, z) if odd else row(t, q, AND)
            j = pbank+shift+a
            S[j] = P[j] = row(t, q, A_NOT_B) if odd else row(z, high)
        S[test+a] = P[test+a] = row(t, z) if odd else row(z, high)
        S[witness+a], P[witness+a] = row(t, z, AND), row(witness+a, z)
    for j in range(width-1):
        S[tree+j] = row(z, high, XOR if j < width//2 else OR)
        P[tree+j] = row(tree+j, z)
    return S, P


def essential(i, j, g):
    return (0 <= i < j < m and 0 <= g < 16 and
            (g ^ (g >> 1)) & 5 != 0 and (g ^ (g >> 2)) & 3 != 0)


def tables(maps):
    return tuple(g for rows in maps for i, j, g in rows)


fixed = tables(build())


def delta(left, right):
    assert tables(left) == tables(right) == fixed
    return {(d, i, col, a) for d, (x, y) in enumerate(zip(left, right))
            for i, (v, w) in enumerate(zip(x, y)) for col in range(2)
            for a in range((m-1).bit_length()) if (v[col] ^ w[col]) >> a & 1}


def proposal(rows, x):
    return sum(((g >> (((x >> i) & 1) + 2*((x >> j) & 1))) & 1) << h
               for h, (i, j, g) in enumerate(rows))


def bits(indices):
    return sum(1 << i for i in indices)


def graph(maps, extra=()):
    """Exhaust the specified free tail bits, in parallel truth columns.
    Only infer a remaining bit when both of its inputs are known.
    All other equations, including those on free bits, must also pass."""
    S, P = maps
    assert len(S) == len(P) == m and tables(maps) == fixed
    assert all(essential(*a) for a in S+P)
    assert all(A[j] == row(z, high) for A in maps for j in (z, high))
    assert proposal(P, 0) == 0
    assert proposal(S, 0) == bits((b,)+data)
    assert proposal(P, proposal(S, 0)) == 0

    free = (q, t, b, r, *extra)
    assert len(set(free)) == len(free) and not ({z, high} & set(free))
    count = 1 << len(free)
    mask = (1 << count)-1
    X, Y = {z: 0, high: 0}, {z: 0, high: 0}
    for a, i in enumerate(free):
        X[i] = mask // ((1 << (1 << a))+1) << (1 << a)

    def column(src, i, j, g):
        a, c = src[i], src[j]
        return {1: mask ^ (a | c), 2: a & (mask ^ c), 4: (mask ^ a) & c,
                6: a ^ c, 8: a & c, 11: a | (mask ^ c),
                13: (mask ^ a) | c, 14: a | c}[g]

    # This only checks the dependency order for the explicit fixtures.
    while len(X)+len(Y) < 2*m:
        old = len(X)+len(Y)
        for rows, src, dst in ((S, X, Y), (P, Y, X)):
            for h, (i, j, g) in enumerate(rows):
                if h not in dst and i in src and j in src:
                    dst[h] = column(src, i, j, g)
        assert len(X)+len(Y) > old
    ok = mask
    for rows, src, dst in ((S, X, Y), (P, Y, X)):
        for h, (i, j, g) in enumerate(rows):
            ok &= mask ^ (dst[h] ^ column(src, i, j, g))

    def decode(record, a):
        return sum(((v >> a) & 1) << i for i, v in record.items())
    found = set()
    while ok:
        a = (ok & -ok).bit_length()-1
        x, y = decode(X, a), decode(Y, a)
        assert proposal(S, x) == y and proposal(P, y) == x
        found.add((x, y))
        ok &= ok-1
    assert all(v & 1 == 0 for v in
               ({x for x, y in found} ^ {y for x, y in found}))
    return found


def start():
    return {(0, bits((b,)+data))}


def path(u=0, shared=0, depart=0, arrive=0):
    """Predicted tag-one labels, computed without evaluating any table."""
    common = bits((t, f, twin)) | (u << r) | shared
    common |= bits(i for i, code in types.items() if (0, u, 1-u, 1)[code])
    common |= bits(test+i for i in range(width) if i.bit_count() % 2)
    blue = common | bits(range(sbank, pbank))
    red = common | 1 | bits(a+i for a in (sbank, pbank)
                            for i in range(2*width) if (i % width).bit_count() % 2)
    return {(blue | depart, red), (red, blue | (1 << b) | arrive)}


def cube(names):
    maps = build()
    labels = [0, 0]
    for (d, i), (a, c) in names.items():
        base = (sbank, pbank)[d]
        maps[d][i] = row(base+a, base+width+c, (NOR, AND)[d])
        x, y = a.bit_count() % 2, c.bit_count() % 2
        labels[d] |= ((not (x or y)) if d == 0 else (x and y)) << i
    assert graph(maps) == start() | path(depart=labels[1], arrive=labels[0])
    return maps


def cube_checks():
    pivot = {(d, i): (d, d) for d, i in product((0, 1), ordinary)}
    orig = cube(pivot)
    middle = next(y for x, y in path() if y & 1)
    trials = 1
    for (d, i), col, digit in product(pivot, range(2), range(k)):
        names = pivot.copy()
        args = list(names[d, i])
        args[col] ^= 1 << digit
        names[d, i] = tuple(args)
        after = cube(names)
        assert delta(orig, after) == {(d, i, col, digit)}
        assert proposal(orig[d], middle) ^ proposal(after[d], middle) == 1 << i
        trials += 1
    rng = Random(2)
    for _ in range(96):
        cube({p: (rng.randrange(width), rng.randrange(width)) for p in pivot})
    print("cube prints", trials+96, "one-digit endpoint movements", trials-1)


def two(cells, vals):
    S, P = build()
    shared = 0
    for a, ((d, i, col, digit), v) in enumerate(zip(cells, vals)):
        base = 0 if d else 1 << (1-digit)
        addr = test + base + (v << digit)
        if d == 0:
            S[i], P[i] = row(addr, (high, z)[col], NOR), row(t, i, AND)
        else:
            h = relay+a
            P[i], S[i] = row(addr, (twin, t)[col], AND), row(h, z, NOR)
            S[h], P[h] = row(i, z, NOR), row(t, h, AND)
            shared |= (1-v) << h
        shared |= v << i
    S[f] = row(cells[0][1], cells[1][1])
    expected = start() if vals[0] == vals[1] else start() | path(shared=shared)
    assert graph((S, P)) == expected
    return S, P


def two_checks():
    shapes = list(product((0, 1), repeat=3))
    trials = 0
    for one, other in product(shapes, repeat=2):
        cells = [(d, i, c, h) for (d, c, h), i in zip((one, other), (6, 17))]
        base = two(cells, (0, 0))
        for vals in [(1, 0), (0, 1), (1, 1)]:
            assert delta(base, two(cells, vals)) == {cell for cell, v in zip(cells, vals) if v}
        trials += 4
    print("two-digit prints", trials, "one-edge", trials//2, "three-edge", trials//2)


if __name__ == '__main__':
    cube_checks()
    two_checks()
