"""Finite port and table incidence checks. No external data or solver."""

from itertools import combinations, product


def rows(n, edges, word):
    return [[(word >> i) & 1 for i, e in enumerate(edges) if v in e]
            for v in range(n)]


def value(bits):
    return sum(bit << i for i, bit in enumerate(bits))


def pieces(n, edges, slope):
    parts = [{v} for v in range(n)]
    for j, (u, v) in enumerate(edges):
        if (slope >> j) & 1:
            a = next(t for t in parts if u in t)
            b = next(t for t in parts if v in t)
            if a != b:
                a.update(b)
                parts.remove(b)
    return [sum(1 << i for i in t) for t in parts]


def parity(v):
    return v.bit_count() & 1


def four_cycle():
    n = 4
    edges = [(0, 1), (1, 2), (2, 3), (0, 3)]
    full = (1 << 65536) - 1
    bit = [full // ((1 << (1 << j)) + 1) << (1 << j) for j in range(16)]
    vs = range(1, 16)

    def inside(s, e):
        return all((s >> i) & 1 for i in e)

    def up(x):
        z = full
        for i in range(16):
            if (x >> i) & 1:
                z &= bit[i]
        return z

    def down(x):
        z = full
        for i in range(16):
            if not (x >> i) & 1:
                z &= full ^ bit[i]
        return z

    positive = [sum(1 << (4 * i + value(bits)) for i, bits in enumerate(rows(n, edges, a)))
                for a in range(16)]
    all_u = 0
    for x in positive:
        all_u |= up(x)
    negative = [0] * 16
    for slope, offset in product(range(16), repeat=2):
        comps = pieces(n, edges, slope)
        rhs = 1 ^ value([parity(value(z)) for z in rows(n, edges, offset)])
        masks = list(map(value, rows(n, edges, slope)))
        y = sum(1 << (4 * u + j) for u in range(n) for j in range(4)
                if parity(masks[u] & j) == ((rhs >> u) & 1))
        included = down(y)
        for s in vs:
            if any(c & s == c and parity(rhs & c) for c in comps):
                negative[s] |= included
    all_v = negative[15]
    assert all_u & all_v == 0

    def projected(s, pin):
        internal = sum(1 << i for i, e in enumerate(edges) if inside(s, e))
        masks = list(map(value, rows(n, edges, internal)))
        result = 0
        for a in range(16):
            if a & ~internal:
                continue
            assignment = full
            for u, t in enumerate(rows(n, edges, a)):
                if not (s >> u) & 1:
                    continue
                available = 0
                for z in range(16):
                    values = {j & masks[u] for j in range(4) if (z >> j) & 1
                              and (not pin or j & masks[u] == j)}
                    # Three distinct points already have the whole binary plane as hull.
                    if value(t) in values or len(values) == 3:
                        available |= up(z << (4 * u))
                assignment &= available
            result |= assignment
        return result

    f = {s: projected(s, False) for s in vs}
    g = {s: projected(s, True) for s in vs}
    for s in vs:
        assert f[s] == full ^ negative[s]
        assert f[s] & all_u == all_u
    print("cycle words", full.bit_count(), "U", all_u.bit_count(), "V", all_v.bit_count(),
          "regional comparisons", len(vs) * full.bit_count())
    checked = 0
    for size in range(1, 5):
        for parts in combinations(vs, size):
            if sum(t.bit_count() for t in parts) != 4 or sum(parts) != 15:
                continue
            if any(a & b for a, b in combinations(parts, 2)):
                continue
            internal = sum(1 << i for i, e in enumerate(edges) if any(inside(t, e) for t in parts))
            anchored = 0
            for a in range(16):
                if not a & ~internal:
                    anchored |= up(positive[a])
            result = full
            for s in parts:
                result &= g[s]
            assert result & anchored == anchored and not result & all_v
            checked += 1
    assert checked == 15
    print("anchored partitions", checked, "word checks", checked * 65536)

    # Use part {0,1}. Its internal address is bit zero. Vary one more exterior port.
    near = []
    for u in (2, 3):
        flexible = (positive[0] | positive[1]) & 255 | (1 << (4 * u))
        near.append(flexible)
        fixed = positive[0] & ~flexible
        face = up(fixed) & down(fixed | flexible)
        for i in range(16):
            if (flexible >> i) & 1:
                x = next(x for x in positive[:2] if (x >> i) & 1)
                y = x ^ (1 << i)
                assert (face & all_u) >> x & 1
                assert (face & (negative[3] | negative[4] | negative[8])) >> y & 1
        assert face & all_v & ~(negative[3] | negative[4] | negative[8]) == 0
    assert (near[0] ^ near[1]).bit_count() == 2
    print("near faces", len(near), "essential positions", sum(z.bit_count() for z in near))


def damaged(n, edges, damage):
    assert all(not ({u, v} <= damage) for u, v in edges)
    stars = [{t for t in range(16) if parity(t) == (v == 0) and (v not in damage or t % 2 == 0)}
             for v in range(n)]
    labels = [{mask: next(iter(vals)) for mask in range(16)
               if len(vals := {parity(t & mask) for t in z}) == 1} for z in stars]
    assert all(15 in lab for lab in labels)
    assert all(1 in labels[v] for v in damage)
    possible = []
    for slope in range(1 << len(edges)):
        masks = list(map(value, rows(n, edges, slope)))
        if all(a in lab for a, lab in zip(masks, labels)):
            rhs = value([lab[a] for a, lab in zip(masks, labels)])
            if parity(rhs):
                possible.append((slope, rhs))
    assert possible == [((1 << len(edges)) - 1, 1)]
    assert 8 * n - sum(map(len, stars)) == 4 * len(damage)
    assert pieces(n, edges, possible[0][0]) == [(1 << n) - 1]
    print("damaged", n, "slopes", 1 << len(edges), "deletions", 4 * len(damage),
          "odd masks and right sides", possible)


if __name__ == "__main__":
    four_cycle()
    damaged(5, list(combinations(range(5), 2)), {0})
    damaged(8, list(product(range(4), range(4, 8))), {0, 1, 2})
