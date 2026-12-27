"""Two K4 copies joined by matching edges, with the charge at vertex 0."""

from itertools import combinations, product
from math import comb

V = 8
edges = [*combinations(range(4), 2), *combinations(range(4, 8), 2),
         *((i, i + 4) for i in range(4))]
incident = [[i for i, edge in enumerate(edges) if v in edge] for v in range(V)]
tree = [0, 1, 2, 6, 7, 8, 12]
free_hard = list(range(7))
K = 4
R = sum(comb(V, j) for j in range(K)).bit_length()
M = V + 1


def bit(word, e):
    return word >> e & 1


def parity(word):
    return word.bit_count() & 1


def add(items):
    res = 0
    for i in items:
        res ^= i
    return res


def columns():
    cols = [1 << i for i in range(R)]
    while len(cols) < M:
        used = {add(group) for j in range(K) for group in combinations(cols, j)}
        cols.append(next(c for c in range(1 << R) if c not in used))
    assert all(add(g) for j in range(1, K + 1) for g in combinations(cols, j))
    return cols


cols = columns()
coded = [[i for i in range(len(edges)) if i not in free] for free in (tree, free_hard)]


def belongs(a, order):
    seed = sum(bit(a, e) << j for j, e in enumerate(order[:R]))
    return all(bit(a, e) == parity(c & seed) for e, c in zip(order, cols))


def tuple_at(a, v):
    return sum(bit(a, e) << j for j, e in enumerate(incident[v]))


def address_literals(star, j):
    return tuple(any(bit(star, t) for t in range(16) if bit(t, j) == b) for b in range(2))


def selectors(e):
    return [tuple(sum(1 << t for t in range(16) if bit(t, incident[v].index(e)) == b)
                  for b in range(2)) for v in edges[e]]


masks = [selectors(e) for e in range(16)]
for mask, vertices, e in zip(masks, edges, range(16)):
    for (zero, one), v in zip(mask, vertices):
        for t in range(16):
            assert (bool(bit(zero, t)), bool(bit(one, t))) == address_literals(
                1 << t, incident[v].index(e))


def pair_xor(x, y):
    return ((x[0] and y[0]) or (x[1] and y[1]),
            (x[0] and y[1]) or (x[1] and y[0]))


def producers(word):
    if any(star.bit_count() >= 2 for star in word):
        return True, True
    pairs = []
    for (x, y), ((u0, u1), (v0, v1)) in zip(edges, masks):
        p = (bool(word[x] & u0), bool(word[x] & u1))
        q = (bool(word[y] & v0), bool(word[y] & v1))
        if not ((p[0] and q[0]) or (p[1] and q[1])):
            return False, False
        pairs.append(p)

    def violation(order):
        for i in range(R, M):
            out = pairs[order[i]]
            for j in range(R):
                if bit(cols[i], j):
                    out = pair_xor(out, pairs[order[j]])
            if out[1]:
                return True
        return False

    return tuple(violation(order) for order in coded)


def raw_rows():
    allowed = [[], []]
    seen = 0
    for a in range(1 << 16):
        row = [1 << tuple_at(a, v) for v in range(V)]
        hs = producers(row)
        assert hs == tuple(not belongs(a, order) for order in coded)
        seen += hs[0] != hs[1]
        for i in (0, 1):
            if not hs[i]:
                allowed[i].append(a)
        # One extra tuple, one missing tuple, and a local disagreement.
        t = tuple_at(a, 0)
        assert all(producers([row[0] | (1 << (t ^ 1)), *row[1:]]))
        assert not any(producers([0, *row[1:]]))
        assert not any(producers([1 << (t ^ 1), *row[1:]]))
    assert seen and len(allowed[0]) == len(allowed[1]) == 1 << (V - 1 + R)
    print("address rows", 1 << 16, "allowed per family", len(allowed[0]), "different", seen)
    for family in allowed:
        # Count all address patterns on all K-edge sets. Equality for
        # smaller sets follows by summing over the unspecified bits.
        def column(e):
            groups = (family[j:j + 8] for j in range(0, len(family), 8))
            data = bytes(sum(bit(a, e) << i for i, a in enumerate(group)) for group in groups)
            return int.from_bytes(data, "little")

        ones = [column(e) for e in range(16)]
        for indices in combinations(range(16), K):
            cells = [(1 << len(family)) - 1]
            for i in indices:
                cells = [part for u in cells for part in (u & ones[i], u & ~ones[i])]
            assert all(cell.bit_count() == len(family) >> K for cell in cells)
    print("four-edge sets per family", comb(16, K))


def tree_graph():
    # Affine forms on Bob's 32 bits, with bit 32 as constant term.
    root = 0
    parent = {root: None}
    order = [root]
    children = [[] for _ in range(V)]
    for v in order:
        for e in tree:
            if v in edges[e]:
                w = sum(edges[e]) - v
                if w not in parent:
                    parent[w] = e
                    order.append(w)
                    children[v].append((w, e))
    assert len(order) == V

    def cell(e, b):
        return 1 << (2 * e + b)

    counts = dict(states=0, equations=0, vertices=(1 << R) - 1, merges=0)
    for seed in range(1 << R):
        addr = {e: parity(c & seed) for e, c in zip(coded[0], cols)}
        charge = [(int(v == root) << 32) ^ add(
            cell(e, addr[e]) for e in incident[v] if e in addr) for v in range(V)]
        total = charge.copy()
        for v in reversed(order):
            total[v] ^= add(total[w] for w, _ in children[v])
        assert total[root] == 1 << 32
        visits = {(root, 0): 1}
        for v in order:
            for incoming in range(1 if v == root else 2):
                counts["states"] += 1
                counts["merges"] += visits[v, incoming] > 1
                parent_bit = 0 if v == root else cell(parent[v], incoming)
                state = total[v] ^ parent_bit
                count = len(children[v])
                counts["vertices"] += (1 << count) - 1
                for bits in product(range(2), repeat=count):
                    local = addr.copy()
                    if v != root:
                        local[parent[v]] = incoming
                    moves = []
                    for (w, e), b in zip(children[v], bits):
                        local[e] = b
                        moves.append(total[w] ^ cell(e, b))
                        visits[w, b] = visits.get((w, b), 0) + 1
                    assert all(e in local for e in incident[v])
                    # A terminal names precisely this vertex and local tuple.
                    defect = (int(v == root) << 32) ^ add(
                        cell(e, local[e]) for e in incident[v])
                    assert defect ^ add(moves) == state
                    counts["equations"] += 1
                    # Sequential column splits plus one fresh port leaf.
                    counts["vertices"] += count + 1
    assert counts["vertices"] < 192 * V * (1 << R)
    print("tree", counts)


def hard_image():
    checked = 0
    # The small example has just one spare free edge after the first
    # half. Edge 7 instead uses the first systematic bit of the seed.
    assert edges[6][0] == edges[7][0] == 4 and coded[1][0] == 7
    for x, y in [(0, 1), (1, 0), (0, 0)]:
        extra = (x << 6) | sum(parity(c & y) << e for e, c in zip(coded[1], cols))
        for left in range(64):
            a = left | extra
            assert (bit(a, 6), bit(a, 7)) == (x, y) and belongs(a, coded[1])
            row = [1 << tuple_at(a, v) for v in range(V)]
            assert not producers(row)[1]
            p, q = not x, bool(x or not y)
            assert p or q
            row[4] = 65535
            assert all(producers(row))
            for b in range(64):
                # Bob's first six tables are (0,b_e), all others (0,0).
                # The entire second copy passes for every tuple.
                defects = [v for v in range(V) if
                           sum(bit(a & b, e) for e in incident[v]) % 2 != (v == 0)]
                assert defects and max(defects) < 4
                for v in defects:
                    t = tuple_at(a, v)
                    assert sum(bit(t, j) * bit(b, e) for j, e in enumerate(incident[v])) % 2 != (v == 0)
                checked += 1
    print("hard pullback pairs across both exclusive and common parts", checked)


def named():
    checked = 0

    def selected(word, table):
        return [bit(table, 2*i + bit(word, i)) for i in range(4)]

    for u, a, table, charge in product(range(16), range(16), range(256), range(2)):
        flip = int(bit(a, 0) == bit(u, 0))
        row = a ^ flip
        b = (table & ~3) | bit(table, flip) | (bit(table, 1 ^ flip) << 1)
        if sum(selected(u, b)) % 2 != charge:
            b ^= 1 << bit(u, 0)
        assert row != u and sum(selected(u, b)) % 2 == charge
        assert selected(row, b) == selected(a, table)
        checked += 1
    print("single-star forced reversals", checked)


if __name__ == "__main__":
    raw_rows()
    tree_graph()
    hard_image()
    named()
