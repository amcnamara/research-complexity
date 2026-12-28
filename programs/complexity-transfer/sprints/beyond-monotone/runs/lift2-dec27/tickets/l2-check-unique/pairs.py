"""Finite adverse checks for l2-check-unique. Standard library, fixed examples."""

from collections import Counter
from itertools import combinations, product


def bit(x, j):
    return (x >> j) & 1


def dot(x, y):
    return (x & y).bit_count() % 2


def cycle(vertices):
    return list(zip(vertices, vertices[1:] + vertices[:1]))


# The labelled column list is (e1, e2, e1+e2, e2, 0).
# Sources 0,1 and zero 2. Forks 3,4,5. Sum 6. Relays 7,8.
# Separate terminals 9..13. Two components before completion.
wires = [(0, 7), (7, 3), (3, 9), (3, 6), (1, 4), (4, 5),
         (4, 6), (5, 10), (5, 12), (6, 8), (8, 11), (2, 13)]
columns = (1, 2, 3, 2, 0)
n = 14
external = list(range(2*n, 2*n+5))
loop = cycle([28, 30, 29, 31, 32])
edges = [(u+b, v+b) for b in (0, n) for u, v in wires]
spare = cycle([0, 1, 2, 9, 10, 11, 12, 13]) + [(7, 8)]
edges += [(u+b, v+b) for b in (0, n) for u, v in spare]
edges += [(u, u+n) for u in range(1, n)] + [(0, 28), (n, 29)]
edges += [e for e in combinations(external, 2) if e != (28, 29)]
edges = [tuple(sorted(e)) for e in edges]
vertices = range(2*n+5)
stars = [[j for j, edge in enumerate(edges) if v in edge] for v in vertices]
assert len(edges) == len(set(edges)) == 2*len(vertices)
assert all(len(s) == 4 for s in stars) and all(u < v for u, v in edges)
assert all(stars[v+n][:sum(e < len(wires) for e in stars[v])] ==
           [e+len(wires) for e in stars[v] if e < len(wires)] for v in range(n))


def read(y, star):
    return sum(bit(y, j) << k for k, j in enumerate(star))


def rows(v, i, x):
    # Address definitions with the used legs first. No assumed slope rules.
    if v in (0, 1):
        return {a for a in range(16) if bit(a, 0) == int(v == i)}
    if v == 2:
        return set(range(16))
    if v in (3, 4, 5):
        return {a for a in range(16) if dot(a, 7) == 0}
    if v == 6:
        return {a for a in range(16) if a & 7 in (0, 7)}
    if v in (7, 8):
        return {a for a in range(16) if a & 3 in (0, 3)}
    return {a for a in range(16) if bit(x, v-9) or not bit(a, 0)}


def valid(row):
    # Exhaust all local slopes and retain the actual right sides.
    b = min(row)
    shifts = {a ^ b for a in row}
    assert len(row) >= 4 and all(a ^ c in shifts for a, c in product(shifts, repeat=2))
    return {s: dot(s, b) for s in range(16) if all(dot(s, a) == 0 for a in shifts)}


def block(i):
    # Exhaust the used bits once, screening with the first nine sites.
    # Every spare address can be set to zero. Check every spare slope locally.
    data = {}
    for x in range(32):
        lists = [rows(v, i, x) for v in range(n)]
        labs = [valid(row) for row in lists]
        for v, label in enumerate(labs):
            used = sum(e < len(wires) for e in stars[v])
            assert all(s < 2**used for s in label)
        for j in range(5):
            assert all(rows(v, i, x) <= rows(v, i, x | 2**j) for v in range(n))
        data[x] = (lists, labs, set(), set())
    for y in range(2**len(wires)):
        a = [read(y, stars[v]) for v in range(n)]
        testrow, testlab = data[0][:2]
        forward = all(a[v] in testrow[v] for v in range(9))
        dual = all(a[v] in testlab[v] for v in range(9))
        if forward or dual:
            for row, lab, pos, pairs in data.values():
                if forward and all(a[v] in row[v] for v in range(9, n)):
                    pos.add(y)
                if dual and all(a[v] in lab[v] for v in range(9, n)):
                    rhs = sum(lab[v][a[v]] << v for v in range(n))
                    pairs.add((y, rhs))
    for x, (_, _, pos, pairs) in data.items():
        zs = {z for z in range(4) if not any(bit(x,j)*dot(z,c)
                                            for j, c in enumerate(columns))}
        sources = {(bit(y,0)+2*bit(y,4), rhs) for y, rhs in pairs}
        assert len(pairs) == len(zs)
        assert sources == {(z, bit(z,i) << i) for z in zs}
        assert bool(pos) == all(bit(z, i) == 0 for z in zs)
        if len(zs) > 1:
            assert any(x & y == x and len(data[y][3]) == 2 for y in range(32))
    return data


def offsets():
    # Fixed paths to vertex 0. Toggling a path toggles exactly its endpoints.
    paths = {0: 0}
    for _ in vertices:
        for j, (u, v) in enumerate(edges):
            if u in paths and v not in paths:
                paths[v] = paths[u] ^ (1 << j)
            if v in paths and u not in paths:
                paths[u] = paths[v] ^ (1 << j)
    assert len(paths) == len(vertices)
    for v, path in paths.items():
        assert sum((read(path, star).bit_count() % 2) << u
                   for u, star in enumerate(stars)) == 1 ^ (1 << v)
    return paths


def exterior():
    # Free spare addresses versus one forced equal-address cycle.
    loop_ids = {edges.index(tuple(sorted(e))) for e in loop}
    assert valid(set(range(16))) == {0: 0}
    for v in external:
        mask = sum(1 << j for j, e in enumerate(stars[v]) if e in loop_ids)
        assert mask.bit_count() == 2
        assert valid({a for a in range(16) if not dot(a, mask)}) == {0: 0, mask: 0}
    masks = []
    for enabled in range(32):
        f = sum(1 << j for t, j in enumerate(sorted(loop_ids)) if bit(enabled, t))
        if all(read(f, stars[v]).bit_count() % 2 == 0 for v in external):
            masks.append(f)
    assert len(masks) == 2


def main():
    paths = offsets()
    exterior()
    counts = Counter()
    table_tests = 0
    for i in (0, 1):
        data = block(i)
        for x, y in product(range(32), repeat=2):
            r, _, p, a = data[x]
            s, _, q, b = data[y]
            pairs = {(u | (w << len(wires)), f | (g << n))
                     for (u, f), (w, g) in product(a, b)}
            assert len(pairs) == len(a)*len(b)
            odd = [(z,h) for z,h in pairs if h.bit_count() % 2]
            assert bool(p and q) == (not odd)
            assert len(odd) == (len(pairs)//2 if odd else 0)
            counts[len(odd)] += 1
            # Every singleton charge, plus one nonsingleton odd charge.
            if len(odd) == 1:
                assert sorted((len(a),len(b))) == [1,2]
                z, h = odd[0]
                for c in [1 << v for v in vertices] + [7]:
                    pin = 0
                    for v in vertices:
                        if bit(c ^ h, v):
                            pin ^= paths[v]
                    for v, row in enumerate(r+s+[set(range(16))]*5):
                        offset = read(pin, stars[v]).bit_count() % 2
                        slope = read(z, stars[v])
                        assert all((dot(slope, word) ^ offset) == bit(c,v) for word in row)
                    table_tests += 1
        # A single failure. Replace the full other block by a coherent
        # deficient block, or introduce a second failure.
        x = 1 << (1-i)
        for y, expected in [(31,1), (1 << i,2), (x,2), (16,4)]:
            assert sum((f ^ (g << n)).bit_count() % 2 for (_, f), (_, g)
                       in product(data[x][3], data[y][3])) == expected
        assert data[1 << i][2] and len(data[1 << i][3]) == 2
    print("vertices, edges, exterior even choices before/after", len(vertices), len(edges), 1, 2)
    print("two-copy cases by odd-pair count", sorted(counts.items()))
    print("common-table checks for unique cases", table_tests)


if __name__ == "__main__":
    main()
