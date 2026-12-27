"""Finite witness checks for the shared charge tree. Python standard library only."""
from collections import defaultdict
from itertools import combinations, product


def build(edges, charged, q, blocks):
    """Return binary host port tables, address forms, and the source coordinates.

    A table entry is zero (disabled), -1 (always), or a one-hot source port.
    A row address form is the parity of a subset of selected source ports.
    Column bit forms have constant coefficient at bit zero.
    """
    vertices = sorted(set(sum(edges, ())))
    cells = {u: [e for e, pair in enumerate(edges) if u in pair] for u in vertices}
    ports = [(u, a) for u in vertices for a in product(range(q), repeat=len(cells[u]))]
    width = len(ports)
    center = {}
    incidence = defaultdict(list)
    all_nodes, wires = [], []

    def node():
        all_nodes.append(len(all_nodes))
        return all_nodes[-1]

    def wire(u, v, form, data):
        assert u != v
        wires.append((u, v, form, data))

    for i in range(blocks):
        for pos, (u, a) in enumerate(ports):
            j = node()
            bit = 1 << (i * width + pos)
            signs = [2 << ((i * len(edges) + e) * q + addr)
                     for e, addr in zip(cells[u], a)]
            if u == charged:
                signs.append(1)
            assert len(set(signs)) == len(signs) and 1 <= len(signs) <= 3
            center[j] = bit, sum(signs)
            for sign in signs:
                incidence[sign].append((u, j, bit))

    def tree(group, sign):
        v = node()
        if len(group) == 1:
            _, j, bit = group[0]
            wire(v, j, bit, sign)
            return v, bit
        mid = len(group) // 2
        acc = 0
        for part in (group[:mid], group[mid:]):
            w, form = tree(part, sign)
            wire(v, w, form, sign)
            acc ^= form
        return v, acc

    root, _ = tree(incidence.pop(1), 1)
    for sign, leaves in incidence.items():
        u, v = sorted({a for a, _, _ in leaves})
        a, first = tree([x for x in leaves if x[0] == u], sign)
        b, _ = tree([x for x in leaves if x[0] == v], sign)
        wire(a, b, first, sign)

    assert len(all_nodes) <= 7 * blocks * width
    # Subdivide every fifth wire. Keep labels unchanged through each path.
    original, wires = wires, []
    for i, (u, v, form, data) in enumerate(original):
        if i % 5 == 0:
            w = node()
            wire(u, w, form, data)
            u = w
        wire(u, v, form, data)
    degree = [0] * len(all_nodes)
    used = len(wires)
    for u, v, _, _ in wires:
        degree[u] += 1
        degree[v] += 1
    assert max(degree) == 3 and min(degree) > 0
    # A cubic cycle-plus-matching core tests the completion and idle edges.
    # The finite core need not witness the asymptotic expansion bound.
    stubs = [u for u, d in enumerate(degree) for _ in range(4 - d)]
    core = [node() for _ in stubs]
    half = len(core) // 2
    assert 2 * half == len(core) >= 6
    for i, a in enumerate(core):
        wire(stubs[i], a, 0, 0)
        wire(a, core[i - 1], 0, 0)
        if i < half:
            wire(a, core[i + half], 0, 0)
    assert len({tuple(sorted((u, v))) for u, v, _, _ in wires}) == len(wires)
    stars = [[] for _ in all_nodes]
    for e, (u, v, _, _) in enumerate(wires):
        stars[u].append(e)
        stars[v].append(e)
    assert all(len(s) == 4 for s in stars)
    # Force the single charge off the guest. Public path mask toggles both cells.
    goal = core[half]
    parent = {root: None}
    todo = [root]
    for x in todo:
        for f in stars[x]:
            u, v, _, _ = wires[f]
            w = u ^ v ^ x
            if w not in parent:
                parent[w] = x, f
                todo.append(w)
    assert len(todo) == len(stars)
    mask = set()
    x = goal
    while x != root:
        x, f = parent[x]
        mask.add(f)
    assert any(f >= used for f in mask)

    host = []
    variables = set()
    fixed = 0
    for w, star in enumerate(stars):
        values = []
        for choice in range(16):
            on = [f for j, f in enumerate(star) if choice >> j & 1]
            if any(f >= used for f in on):
                val = 0
            elif w in center:
                val = center[w][0] if len(on) == degree[w] else (0 if on else -1)
            else:
                val = -int(len(on) % 2 == (w == root))
            values.append(val)
            if val == 0:
                continue
            # Symbolically compare the host parity residual with a source
            # residual, or with zero. This checks every choice of Bob tables.
            residual = int(w == goal) ^ (sum(f in mask for f in star) % 2)
            for f in on:
                residual ^= wires[f][3]
            if val == -1:
                fixed += 1
                assert residual == 0
            else:
                assert residual == center[w][1]
                variables.add(val)
        host.append(([wires[f][2] for f in star], values))
    assert variables == {1 << i for i in range(blocks * width)}
    assert fixed > len(host)  # All projected negatives trip the global threshold.

    def row(selected):
        read = 0
        for forms, values in host:
            idx = sum(((s & selected).bit_count() % 2) << j for j, s in enumerate(forms))
            value = values[idx]
            if value != -1:
                assert value & selected
                read |= value
        assert read == selected

    def raw(a):
        return sum(1 << i for i, (u, t) in enumerate(ports)
                   if t == tuple(a[e] for e in cells[u]))

    gap = raw([0] * len(edges))
    for i, (u, _) in enumerate(ports):
        if u == charged:
            gap ^= 1 << i
    raw_words = [raw(a) for a in product(range(q), repeat=len(edges))]
    assert q == 2 and all(x & gap != x for x in raw_words)
    for word in raw_words + [gap]:
        for i in range(blocks):
            row(word << (width * i))
    print(f"blocks={blocks} width={width} v={len(host)} P={16 * len(host)} "
          f"fixed={fixed} rows+gap={blocks * (len(raw_words) + 1)} "
          f"column variables={blocks * q * len(edges)}")
    return row, ports, raw_words, gap


def tiny_product():
    # Path endpoints have one data edge. The middle has two plus the charge.
    row, ports, raw, gap = build([(0, 1), (1, 2)], 1, 2, 2)
    assert len(ports) == 8
    columns = []
    for b in product((0, 1), repeat=4):
        col = 0
        for j, (u, t) in enumerate(ports):
            valid = (b[t[0]] == 0 if u == 0 else
                     b[2 + t[0]] == 0 if u == 2 else b[t[0]] != b[2 + t[1]])
            col |= valid << j
        columns.append(col)
    # At this size the only extra minimal positive certificate is the word
    # missing its middle 00 tuple. Include every odd set of middle tuples.
    extra = []
    for a, b in product((0, 1), repeat=2):
        positions = [(0, (a,)), (2, (b,))]
        positions += [(1, t) for t in product((0, 1), repeat=2) if t != (a, b)]
        extra.append(sum(1 << ports.index(pt) for pt in positions))
    assert gap in extra
    witnesses = {}
    for x in range(256):
        pos = next((s for s in raw + extra if s & x == s), None)
        neg = any(x & c == x for c in columns)
        assert neg == (pos is None)
        witnesses[x] = pos
    for s in raw + extra:
        row(s)
        row(s << 8)
    # Upward extension from a single supported row, downward from a pair
    # of independently chosen columns (already checked symbolically).
    counts = [0, 0, 0]
    for x, y in product(range(256), repeat=2):
        positive = witnesses[x] or witnesses[y]
        has_raw = any(s & x == s or s & y == s for s in raw)
        assert not has_raw or positive
        counts[0 if not positive else 1 if has_raw else 2] += 1
    print("All-negative, raw positive, extra span positive:", counts)
    assert all(counts) and sum(counts) == 65536


if __name__ == "__main__":
    tiny_product()
    cubic = list(combinations(range(4), 2))
    cubic.remove((0, 1))
    cubic.extend([(0, 4), (1, 4)])
    for copies in (1, 2, 4):
        build(cubic, 4, 2, copies)
