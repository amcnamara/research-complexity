"""Small synthetic instances for the formula obstructions. Python 3 standard library."""
from functools import lru_cache
from itertools import product

from check_layout import row
from layout import Layout, description, tiles


def const(value, k=2):
    return row((), lambda: value, k)


def word(m, positions):
    return sum(1 << (m-1-j) for j in positions)


def unary(z, r, j):
    n = len(z)
    m, tag, fixed = 2*n+3, 1, 2
    slot, data = 3+n+r, range(3, 3+n)
    s, p = [const(0, 1)]*m, [const(0, 1)]*m
    s[fixed] = row((slot,), lambda x: 1-x, 1)
    s[tag] = row((slot,), int, 1)
    for t, bit in zip(data, z):
        s[t] = row((slot,), lambda x: x & bit, 1)
    p[slot] = row((data[j],), int, 1)
    simple = word(m, [fixed])
    leaf = word(m, [slot])
    dest = word(m, [tag] + [t for t, b in zip(data, z) if b])
    edges = [(0, simple)] + ([(leaf, dest)] if z[j] else [])
    return s+p, edges, (m+slot,), set(range(m)), leaf


def unique_unary(z, r, j):
    n = len(z)
    m, tag = 2*n+2, 1
    slot, data = 2+n+r, range(2, 2+n)
    s, p = [const(0, 1)]*m, [const(0, 1)]*m
    ones = [tag] + [i for i, b in zip(data, z) if b]
    for i in ones:
        s[i] = const(1, 1)
        p[i] = row((slot,), int, 1)
    s[slot] = row((data[j],), int, 1)
    a = word(m, ones)
    edges = [(0, a)] + ([(a, word(m, ones+[slot]))] if z[j] else [])
    return s+p, edges, (slot,), set(range(m)), a


def tags(z, r, j):
    n = len(z)
    m, a, b, c = 2*n+4, 1, 2, 3
    slot, data = 4+n+r, range(4, 4+n)
    s, p = [const(0)]*m, [const(0)]*m
    s[0], s[a] = row((slot,), int), row((a, b), lambda x, y: not (x or y))
    s[b], s[c] = row((a,), int), row((b,), int)
    p[a], p[b] = [row(names, lambda x, y: x and not y) for names in ((b,c), (c,slot))]
    for t, bit in zip(data, z):
        s[t] = row((b,), lambda x: (1-x)*bit)
        p[t] = row((b,c), lambda x, y: (x | y)*bit)
    s[slot] = row((data[j], slot), lambda x, y: x ^ y)
    p[slot] = row((c, 0), lambda x, y: x & y)
    zs = [t for t, value in zip(data, z) if value]
    first = word(m, [a]+zs)
    second = word(m, [b]+zs+([slot] if z[j] else []))
    blue, red = word(m, [c]), word(m, [0, c])
    edges = [(0, first), (first, second), (second, red if z[j] else blue)]
    return s+p, edges, (slot,), set(range(m)), red


def prefix(f, r, query):
    k, j = query
    n = len(f)
    assert 3 <= j <= n-2 and all(3 <= t <= n-2 for t in f)
    m = 5*n+1
    # X uses one-based mathematical subscripts, Y uses Python indices.
    x, y = range(1, n+1), range(n+1, 2*n+1)
    v, w, g = (2*n+3*r+i for i in (1,2,3))
    s, p = [const(0)]*m, [const(0)]*m
    s[0], p[0] = row((v,), int), row((w,), int)
    s[1] = const(1)
    for t in x[1:]:
        s[t] = row((t-1, t), lambda a, b: a | b)
    for t in x[:-1]:
        p[t] = row((t+1,), int)
    for t, h in zip(y, f):
        s[t], p[t] = row((h-1,), int), row((h+1,), int)
    s[v], p[v] = row((j-2,), int), row((j,), int)
    s[w], p[w] = row((j,), int), row((j+2,), int)
    s[g], p[g] = row((y[k], g), lambda a, b: a & (1-b)), row((g,), int)

    def stage(t):
        live = [i for i in x if i <= t] + [i for i, h in zip(y, f) if h <= t]
        live.extend(i for i, h in [(0, j), (v, j-1), (w, j+1)] if h <= t)
        return word(m, live)

    edges = [(stage(t), stage(t+1)) for t in range(f[k])]
    return s+p, edges, (v, w, g, m+v, m+w), {0, *x, *y, v, w, g}, edges[-1][1]


@lru_cache(None)
def input_planes(n):
    # Consecutive assignments are packed into bit positions of Python integers.
    assert n <= 16
    mask = (1 << (1 << n))-1
    strides = [1 << (n-1-i) for i in range(n)]
    return mask, [(mask // ((1 << step)+1)) << step for step in strides]


def edge_census(rows, edges, active):
    """Compare the complete mutual relation to the stated edges, including loops."""
    m = len(rows)//2
    ids = sorted(active)
    mask, variables = input_planes(len(ids))
    x = [0]*m
    for i, plane in zip(ids, variables):
        x[i] = plane
    for i in set(range(m))-active:
        assert not any(rows[i][1]) and not any(rows[i+m][1])

    def evaluate(row_data, inputs):
        names, table = row_data
        answer = 0
        for k, bit in enumerate(table):
            if bit:
                part = mask
                for l, name in enumerate(names):
                    part &= inputs[name] if (k >> l) & 1 else inputs[name] ^ mask
                answer |= part
        return answer

    s = [evaluate(a, x) for a in rows[:m]]
    mutual = mask
    for i, a in enumerate(rows[m:]):
        assert a[1][0] == 0
        mutual &= mask ^ (x[i] ^ evaluate(a, s))
    wanted = 0
    for u, v in edges:
        idx = 0
        for i in ids:
            idx = 2*idx + (u >> (m-1-i) & 1)
        assert word(m, [i for i in ids if (u >> (m-1-i)) & 1]) == u
        wanted |= 1 << idx
        assert word(m, [i for i in range(m) if (s[i] >> idx) & 1]) == v
    assert mutual == wanted and edges[0][0] == 0 and edges[0][1] != 0


@lru_cache(None)
def net(m, locality):
    return Layout(m, locality)


def patch(rows, v, expected):
    """Count signed full triangles in a specified diagonal tile only."""
    m, k = len(rows)//2, len(rows[0][0])
    x, y = 24*(1 << m)+16*v, 1+16*v
    pts = [(x+b, y+c) for b, c in product(range(17), repeat=2)]
    observed = net(m, k).batch(pts, description(m, k, rows))
    signs = []
    for b, c in product(range(16), repeat=2):
        u = 17*b+c
        values = [observed[u+i] for i in (0, 17, 18, 1)]
        signs.extend(filter(None, tiles.square(*values, False)))
    assert signs == expected


def check(kind, n, outside, inside):
    blocks = set()
    total, patches = 0, 0
    for r in range(n):
        by_query, responses = {}, set()
        block = None
        for z in outside:
            fixed = None
            profile = []
            for query in inside:
                rows, edges, slots, active, tile = kind(z, r, query)
                m, k = len(rows)//2, len(rows[0][0])
                h = max(1, (m-1).bit_length())
                indices = tuple(t*(k*h+(1 << k))+i for t in slots for i in range(h))
                if block is None:
                    block = indices
                assert block == indices and len(set(block)) == len(block)
                data = description(m, k, rows)
                live = tuple(data[i] for i in indices)
                assert by_query.setdefault(query, live) == live
                for i in indices:
                    data[i] = None
                if fixed is None:
                    fixed = data
                assert data == fixed
                edge_census(rows, edges, active)
                if kind is unary:
                    answer = len(edges) == 2
                    assert answer == bool(z[query])
                    assert all(max(u, v) < 1 << (m-1) for u, v in edges)
                    expected = [-1] if answer else []
                elif kind is unique_unary:
                    assert len(edges) == 1 or edges[0][1] == edges[1][0]
                    assert all(max(u, v) < 1 << (m-1) for u, v in edges)
                    answer = edges[-1][1] == tile
                    assert answer == (not z[query])
                    expected = [1] if answer else []
                else:
                    assert edges[0][0] == 0
                    assert all(a[1] == b[0] for a, b in zip(edges, edges[1:]))
                    answer = edges[-1][1] >> (m-1)
                    if kind is prefix:
                        assert answer == int(query[1] <= z[query[0]])
                    else:
                        assert answer == z[query]
                    expected = [1] if kind is prefix or answer else []
                if r == 0 and z in (outside[0], outside[-1]) and query in (inside[0], inside[-1]):
                    patch(rows, tile, expected)
                    patches += 1
                profile.append(int(answer))
                total += 1
            responses.add(tuple(profile))
        assert len(responses) == len(outside)
        assert len(set(by_query.values())) == len(inside)
        assert blocks.isdisjoint(indices)
        blocks.update(indices)
    print(kind.__name__, total, "graphs,", n, "disjoint blocks,",
          len(outside), "profiles per block,", patches, "tile checks")


if __name__ == "__main__":
    for family in (unary, unique_unary, tags):
        check(family, 3, list(product((0, 1), repeat=3)), list(range(3)))
    check(prefix, 6, list(product((3, 4), repeat=6)), list(product(range(6), (3, 4))))
