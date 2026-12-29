"""Integral lifted relators for the prescribed filled plats. Standard library only."""
from math import prod

from filling import orientations

S = range(5)
ID = tuple(S)
J = (-1, 2, 1, -3, 4, 3) * 5
COLORS = ("21435", "42513", "15432")
SOURCE = (1, 2, 3) + tuple(i + (2 if i > 0 else -2) for i in J)
SUPPLIED = (COLORS[0],) + COLORS


def slots(word):
    return [(abs(x), 1 if x > 0 else -1) for x in word]


def mul(x, y):
    return tuple((y[j][0], tuple(a + b for a, b in zip(v, y[j][1], strict=True)))
                 for j, v in x)


def inv(x):
    y = [None] * 5
    for i, (j, v) in enumerate(x):
        y[j] = i, tuple(-a for a in v)
    return tuple(y)


def power(x, n):
    """Factor a signed power into closed walks around each cycle and a tail."""
    out = []
    for i in S:
        j, cycle = i, []
        while True:
            cycle.append(x[j][1])
            j = x[j][0]
            if j == i:
                break
        q, r = divmod(n, len(cycle))
        for _ in range(r):
            j = x[j][0]
        out.append((j, tuple(q * sum(c) + sum(c[:r]) for c in zip(*cycle))))
    return tuple(out)


def perm(x):
    return tuple(j for j, _ in x)


def tree(colors):
    """Lexicographically first spanning tree on positive generator edges."""
    part = list(S)
    drop = []
    for k, color in enumerate(colors):
        p = [int(i)-1 for i in color]
        assert all(p[p[i]] == i for i in S)
        for i in S:
            u, v = part[i], part[p[i]]
            if u != v:
                drop.append(5*k + i)
                part = [u if j == v else j for j in part]
    assert len(drop) == 4
    return drop


def lift(colors, blocks):
    """Use first upper port down, ordered bottom pairs then preferred relation."""
    b = len(colors)
    omit = tree(colors)
    keep = [j for j in range(5*b) if j not in omit]
    top = [tuple((int(c)-1, tuple(int(5*k+i == j) for j in keep))
                 for i, c in enumerate(color)) for k, color in enumerate(colors)]
    one = tuple((i, (0,)*len(keep)) for i in S)
    arcs = [a for g in top for a in (g, inv(g))]
    names = list(range(2*b))
    paths = [one]*(2*b)
    directions, _ = orientations(2*b, [i for i, e in blocks if e % 2], 1)
    w = 0
    for index, e in blocks:
        if not e:
            continue
        i = index - 1
        p, q = names[i:i+2]
        w += e * directions[p] * directions[q]
        a, c = arcs[i:i+2]
        d, odd = divmod(e, 2)
        if d:
            h = power(mul(a, c), d)
            for s, x in [(p, a), (q, c)]:
                paths[s] = mul(paths[s], mul(power(x, -d), h))
            t = inv(h)
            a, c = mul(t, mul(a, h)), mul(t, mul(c, h))
        if odd:
            paths[p] = mul(paths[p], c)
            a, c = c, mul(inv(c), mul(a, c))
            names[i], names[i+1] = q, p
        arcs[i:i+2] = a, c

    travel, s = [], 0
    m, raw = top[0], one
    for _ in range(b):
        t = names[names.index(s) ^ 1]
        assert directions[s] == 1 and directions[t] == -1
        travel.extend((s, t))
        raw = mul(raw, mul(paths[s], inv(paths[t])))
        s = t ^ 1
    assert s == 0 and sorted(travel) == list(range(2*b))
    longitude = mul(power(m, -w), raw)
    assert perm(longitude) == perm(m)
    rels = [mul(x, y) for x, y in zip(arcs[::2], arcs[1::2])]
    rels.append(mul(m, power(longitude, 15)))
    assert all(perm(r) == ID for r in rels)
    return [row for r in rels for _, row in r], w, travel


def smith(rows):
    """Integer pivot and remainder steps, including the divisibility test."""
    a = [list(row) for row in rows]
    out = []
    while a and a[0]:
        nz = [(abs(x), i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x]
        if not nz:
            break
        _, u, v = min(nz)
        a[0], a[u] = a[u], a[0]
        for row in a:
            row[0], row[v] = row[v], row[0]
        if a[0][0] < 0:
            a[0] = [-x for x in a[0]]
        p = a[0][0]
        for i in range(1, len(a)):
            q = a[i][0] // p
            a[i] = [x - q*y for x, y in zip(a[i], a[0])]
        if any(row[0] for row in a[1:]):
            continue
        for j in range(1, len(a[0])):
            q = a[0][j] // p
            for row in a:
                row[j] -= q * row[0]
        if any(a[0][1:]):
            continue
        bad = next((row for row in a[1:] if any(x % p for x in row)), None)
        if bad is not None:
            a[0] = [x + y for x, y in zip(a[0], bad)]
            continue
        out.append(p)
        a = [row[1:] for row in a[1:]]
    assert all(y % x == 0 for x, y in zip(out, out[1:]))
    return out


def check():
    from witness import presentation
    from transport import append_cap

    assert append_cap(2, ()) == (SOURCE, 3)
    assert tree(SUPPLIED) == [0, 2, 10, 12]
    assert tree(COLORS) == [0, 2, 5, 7]
    for k in (0, 1, -1, 2, 30):
        n = 1 + 60*k
        word = (1,) + (2 if n > 0 else -2,)*abs(n) + SOURCE[2:]
        mat, w, travel = lift(SUPPLIED, [(1, 1), (2, n)] + slots(SOURCE[2:]))
        assert (mat, w, travel) == lift(SUPPLIED, slots(word))
        assert travel == [0, 6, 7, 4, 5, 3, 2, 1] and w == 9 + 60*k
        # Compare direct Smith form with that of the predicted direct sum.
        ds = smith(mat)
        expected = [112, 336, abs(n), abs(n)]
        diag = [[x*int(i == j) for j in range(4)] for i, x in enumerate(expected)]
        assert ds == [1]*12 + smith(diag)
        assert prod(ds) == 37632*n*n
        print("supplied", n, "letters", len(word), "writhe", w, "order", prod(ds),
              "factors", [d for d in ds if d > 1])

    for k, expected in ((0, [112, 336]), (1, [2, 696864])):
        e = 60*k - 1
        word = J[:15] + (3 if e > 0 else -3,)*abs(e) + J[16:]
        mat, w, travel = lift(COLORS, slots(J[:15]) + [(3, e)] + slots(J[16:]))
        raw, _, tour, wr = presentation(word, COLORS)
        assert mat == [tuple(x for i, x in enumerate(row) if i not in tree(COLORS))
                       for row in raw]
        assert w == wr == 10 - 60*k and travel == tour
        ds = smith(mat)
        assert ds == [1]*9 + expected
        print("six-plat", e, "letters", len(word), "writhe", w, "order", prod(ds),
              "factors", expected)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
