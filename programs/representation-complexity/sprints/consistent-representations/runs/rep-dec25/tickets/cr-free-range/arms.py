"""Two copies of a branching arm with every identity/mixing setting.
Also test the crossed digit construction without approximate logarithms.
"""
from fractions import Fraction as F
from itertools import product
from math import prod

# Site 0 is the center. The two signs meet on edge 1--3.
LINKS = [(0, 1), (1, 2), (1, 3), (3, 4)]
BITS = list(product(range(2), repeat=4))
M = ((1, 1), (1, 2))


def exponent(bits):
    a, b, c, d = bits
    return (1+16*a, 16*b, -16*c, -32*d)


def scale(assign, e):
    return F(2)**sum(u*(1-2*s) for s, u in zip(assign[1:], e))


def path(assign, switches, e):
    return scale(assign, e)*prod(M[assign[i]][assign[j]] if b
                                 else int(assign[i] == assign[j])
                                 for (i, j), b in zip(LINKS, switches))


def estimate(s, t, switches, e):
    # Contract the copy edges. The two forced spins are the center at
    # site 0 and the plus endpoint of the cut at site 1.
    names = list(range(5))
    for (i, j), cut in zip(LINKS, switches):
        if not cut:
            a, b = names[i], names[j]
            names = [a if u == b else u for u in names]
    forced = {names[0]: s}
    if names[1] in forced and forced[names[1]] != t:
        return F(0)
    forced[names[1]] = t
    tag = tuple(forced.get(parent, int(i >= 3)) for i, parent in enumerate(names))
    assert path(tag, switches, e) >= scale(tag, e)
    return scale(tag, e)


def cases():
    count = zero = 0
    accum = {}
    for word, switches in product(BITS, repeat=2):
        e = exponent(word)
        by_center = []
        for s in range(2):
            entries = [(a[0], path((s,)+a, switches, e)) for a in BITS]
            parts = []
            for t in range(2):
                weight = sum(w for h, w in entries if h == t)
                q = estimate(s, t, switches, e)
                assert q <= weight <= 2**8*q
                zero += q == 0
                count += 1
                parts.append(weight)
            assert sum(parts) == sum(w for _, w in entries)
            by_center.append(sum(parts))
        accum[word, switches] = by_center
    # The two open coordinates can distinguish the shared center state.
    u, v = accum[(1, 0, 0, 0), (1, 0, 0, 0)], accum[(0, 0, 1, 0), (1, 0, 0, 0)]
    dot = lambda x, y: sum(a*b for a, b in zip(x, y))
    assert dot(u, u)*dot(v, v)-dot(u, v)**2 > 0
    print("conditional cases", count, "empty", zero, "coupled minor positive")


def crossed():
    # K4, with arbitrary side of the low bit of each edge, and an
    # independent placement of high bits. Check a matching on all balanced
    # vertex cuts with every low-bit placement.
    edges = [(i, j) for i in range(4) for j in range(i+1, 4)]
    tests = entries = 0
    for mask in range(16):
        if mask.bit_count() != 2:
            continue
        side = lambda v: mask >> v & 1
        pair = list(zip([i for i in range(4) if side(i)],
                        [i for i in range(4) if not side(i)]))
        for low in product(range(2), repeat=6):
            picked = [p[low[edges.index(tuple(sorted(p)))]] for p in pair]
            assert all(side(i) != low[edges.index(tuple(sorted(p)))]
                       for i, p in zip(picked, pair))
            rows, cols = [], []
            for a, b in product(range(2), repeat=2):
                x = [0]*4
                x[picked[0]], x[picked[1]] = a, b
                row = col = 0
                for l, (i, j) in enumerate(edges):
                    u, v = divmod(x[i]+x[j], 2)
                    bit = (l+mask) % 2
                    terms = [(side(i), x[i]), (side(j), x[j]), (low[l], -v), (bit, -2*u)]
                    row += 8**l*sum(c for s, c in terms if s)
                    col += 8**l*sum(c for s, c in terms if not s)
                assert row == -col
                rows.append(row)
                cols.append(col)
            assert len(set(rows)) == 4
            z = sorted(rows)
            for i in range(3):
                for j in range(3):
                    d = lambda u, v: abs(z[u]-z[v])
                    gap = d(i+1, j+1)-d(i, j+1)-d(i+1, j)+d(i, j)
                    assert gap == (-2*(z[i+1]-z[i]) if i == j else 0)
                    entries += 1
            tests += 1
    print("crossed cuts", tests, "mixed differences", entries)


if __name__ == "__main__":
    cases()
    crossed()
