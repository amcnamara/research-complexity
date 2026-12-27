"""Exact weight comparison for a three-column binary span predicate."""
from itertools import product
from joint import ROW, COL, FULL, plane, points, subset, weight

# Equality at variables 0,1,2. Permissions 3,4,5. Equations 6 and 7
# ask for z0+z2=1 and z1+z2=1. Each link has two interior relays.
links = [(0, 3), (1, 4), (2, 5), (0, 6), (2, 6), (1, 7), (2, 7)]
paths = [[u, 8 + 2*i, 9 + 2*i, v] for i, (u, v) in enumerate(links)]
edges = [e for path in paths for e in zip(path, path[1:])]
matrix_edges = list(range(len(edges)))
edges.extend([(22, 23), (24, 25), (25, 26), (26, 27)])
core = 28
need = [u for u in range(core) for _ in range(4-sum(u in e for e in edges))]
n = len(need)
assert n % 2 == 0 and n >= 4
edges.extend((u, core+i) for i, u in enumerate(need))
edges.extend((core+i, core+(i+1) % n) for i in range(n))
edges.extend((core+i, core+i+n//2) for i in range(n//2))
order = core+n
vs = range(order)
star = [[e for e, pair in enumerate(edges) if u in pair] for u in vs]
assert all(len(s) == 4 for s in star)
assert len(set(map(frozenset, edges))) == 2*order


def word(active):
    return [1 << sum((e in active) << j for j, e in enumerate(star[u])) for u in vs]


def cover(slopes, odd):
    assert len(odd) % 2 == 1
    return [plane(sum((e in slopes) << j for j, e in enumerate(star[u])), int(u in odd))
            for u in vs]


def projection(bits, base):
    y = [1] * order
    for i in range(3):
        used = len([e for e in star[i] if e in matrix_edges])
        y[i] |= 1 << ((1 << used) - 1)
        if bits >> i & 1:
            y[3+i] = 3
    y[6] = y[7] = 6
    for u in range(8, 22):
        y[u] = (1 << 0) | (1 << 3)
    y[24:28] = [3, 5, 3, 3]
    want = base + bits.bit_count()
    remaining = want - weight(y)
    assert remaining >= 0
    for u in [*range(8, 22), *range(core, order)]:
        possible = FULL if u >= core else plane(3, 0)
        for j in points(possible & ~y[u]):
            if not remaining or y[u].bit_count() == 8:
                break
            y[u] |= 1 << j
            remaining -= 1
    assert weight(y) == want
    return y


def verify(bits, base):
    y = projection(bits, base)
    c = y.copy()
    wires = [[0] * order for _ in range(4)]
    solution = next((z for z in range(8) if not z & ~bits and
                     (z & 5).bit_count() % 2 and (z & 6).bit_count() % 2), None)
    swaps = 0
    if solution is not None:
        edge = 21
        u, v = edges[edge]
        c[u] = c[v] = 0
        wires[0][u] = wires[2][v] = 1
        wires[1][u] = wires[3][v] = 2
        on = {j for j in matrix_edges if solution >> links[j//3][0] & 1}
        r0, r1 = word(on), word(on | {edge})
        target_cover = cover({edge}, {u})
    else:
        # One of the two equations has both columns forbidden.
        missing = 0 if not bits & 1 else 1
        assert not bits & ((1 << missing) | 4)
        equation = 6 + missing
        slopes = {j for j in matrix_edges if
                  links[j//3][0] in (missing, 2)
                  and links[j//3][1] in (3+missing, 5, equation)}
        target_cover = cover(slopes, {equation})
        assert subset(y, target_cover)
        edge = 23
        u, v = edges[edge]
        c[u] = c[v] = 0
        wires[1][u], wires[2][v] = y[u], y[v]
        wires[0][u] = (1 << 1) | (1 << 5)
        wires[3][v] = (1 << 3) | (1 << 7)
        change = {j for j in matrix_edges if
                  all(y[w].bit_count() > 1 for w in edges[j])}
        r0 = word({22})
        r1 = word(change | {23, 24})
        for w in range(22):
            if r0[w] & y[w] and r1[w] & y[w]:
                continue
            swaps += 1
            assert r0[w] != r1[w]
            for pool, i, j in [(y[w], 2, 1), (FULL ^ y[w], 0, 3)]:
                left, right = r0[w] & pool, r1[w] & pool
                if not left:
                    left = 1 << points(pool ^ right)[0]
                if not right:
                    right = 1 << points(pool ^ left)[0]
                wires[i][w], wires[j][w] = left, right
            c[w] &= ~(wires[2][w] | wires[1][w])
    for w in vs:
        occupied = c[w]
        for wire in wires:
            assert not occupied & wire[w]
            occupied |= wire[w]
    cols = {6: target_cover, 9: cover({edge}, {v}),
            3: cover(set(), {v}), 12: cover(set(), {u})}
    for src in range(16):
        out = c.copy()
        for i in range(4):
            if src >> i & 1:
                out = [a | b for a, b in zip(out, wires[i])]
        if src in ROW + COL:
            assert weight(out) == weight(y)
        if src == (5 if solution is not None else 6):
            assert out == y
        for i, witness in zip(ROW, [r0, r1]):
            if src & i == i:
                assert subset(witness, out)
        for i in COL:
            if not src & ~i:
                assert subset(out, cols[i])
    return int(solution is not None), swaps


if __name__ == "__main__":
    total = yes = changed = 0
    for shift, x in product(range(3*order-3, 6*order+1), range(8)):
        result, swaps = verify(x, shift)
        yes += result
        changed += swaps
        total += 1
    print("order, ports, yes, no, swaps, raw tied weights, closure words",
          order, 16*order, yes, total-yes, changed, total*6, total*16)
