"""Finite structural tests for the overlapping-layer notes. No external input."""
from collections import defaultdict, deque
from itertools import combinations, product


def bit(x, i):
    return (x >> i) & 1


def pack(bits):
    return sum(b << i for i, b in enumerate(bits))


def example(n, chords=True):
    # Left labels are 0,...,n-1. The first matching followed by the
    # second is a deliberately bad order on the alternating cycle.
    edges = [(i, (i + t) % n) for t in (0, 1) for i in range(n)]
    if not chords:
        return edges
    adj = [set() for _ in range(2 * n)]

    def add(i, j):
        assert n + j not in adj[i]
        adj[i].add(n + j)
        adj[n + j].add(i)

    for i, j in edges:
        add(i, j)
    used = set()
    g = max(4, (n.bit_length() - 1) // 2)
    for i in range((n + 1) // 2):
        # No destination closer than g-1 can be chosen.
        dist = {i: 0}
        todo = deque([i])
        while todo:
            v = todo.popleft()
            if dist[v] < g - 2:
                for u in adj[v]:
                    if u not in dist:
                        dist[u] = dist[v] + 1
                        todo.append(u)
        j = next(j for j in range(n) if j not in used and n + j not in dist)
        used.add(j)
        add(i, j)
        edges.append((i, j))
    assert all(2 <= len(a) <= 3 for a in adj)
    assert len(set(edges)) == (5 * n + 1) // 2
    return edges


def layer(edges, side, labels):
    # Colour is low bit 0. The row with offset one has Python index 0.
    return pack(bit(labels, e[side]) ^ (e[0] == 0) for e in edges) << 1


def proposals(n, edges):
    pi = [next(k for k, e in enumerate(edges, 1) if e[0] == i) for i in range(n)]
    rho = [next(k for k, e in enumerate(edges, 1) if e[1] == j and e[0])
           for j in range(n)]
    names = [pi[j] for _, j in edges] + [rho[i] for i, _ in edges]
    assert max(names.count(k) for k in set(names)) <= 6
    cube = range(2 << len(edges))
    succ = [pack((i == 0) ^ bit(x, pi[j]) for i, j in edges) << 1 for x in cube]
    pred = [pack(bit(x, rho[i]) for i, _ in edges) << 1 for x in cube]
    return succ, pred


def mutual(succ, pred):
    assert pred[0] == 0 and succ[0] and pred[succ[0]] == 0
    rows = {x for x, y in enumerate(succ) if pred[y] == x}
    cols = {y for y, x in enumerate(pred) if succ[x] == y}
    assert {succ[x] for x in rows} == cols
    return rows, cols, (rows ^ cols) - {0}


def supports(m, table):
    """Exact essential input sets for all output bits by Boolean differences."""
    sets = [set() for _ in range(m)]
    for i in range(m):
        changes = 0
        for x, y in enumerate(table):
            changes |= y ^ table[x ^ (1 << i)]
        for j in range(m):
            if bit(changes, j):
                sets[j].add(i)
    return sets


def tree(n, edges, x):
    # All diagonal edges and the first n-1 shifted edges form a tree.
    left, right = [0], [bit(x, 1)]
    for i in range(1, n):
        right.append(left[-1] ^ bit(x, n + i))
        left.append(right[-1] ^ bit(x, i + 1))
    extra = [bit(x, k) ^ left[i] ^ right[j]
             for k, (i, j) in enumerate(edges[2*n - 1:], 2*n)]
    return pack([x & 1] + left[1:] + right + extra)


def tables(n, edges):
    m = 1 + len(edges)
    cube = range(1 << m)
    targets = (1 << m) - 8
    yield "identity", list(cube), 1, 1
    yield "fanout", [x ^ (targets * bit(x, 1)) for x in cube], 2, 2
    yield "and", [x ^ (targets * bit(x, 1) * bit(x, 2)) for x in cube], 3, 3
    yield "gate", [x ^ ((1 << (m-1)) * bit(x, 1) * bit(x, 2)) for x in cube], 3, 3
    yield "tree", [tree(n, edges, x) for x in cube], m - 1, 3


def renamed(n, name, forward, a, b, succ, pred, old):
    m = len(succ).bit_length() - 1
    assert forward[0] == 0 and set(forward) == set(range(1 << m))
    inv = [None] * len(forward)
    for x, y in enumerate(forward):
        assert x % 2 == y % 2
        inv[y] = x
    reads, uses = supports(m, forward), supports(m, inv)
    assert max(map(len, reads)) <= a and max(map(len, uses)) <= b
    cap = 6 if name == "tree" else a * b
    s, p = ([forward[f[x]] for x in inv] for f in (succ, pred))
    assert all(max(map(len, supports(m, f))) <= cap for f in (s, p))
    new = mutual(s, p)
    assert new == tuple({forward[x] for x in part} for part in old)
    if name == "tree":
        for y in range(1 << m):
            common = y % 2 == 0 and y >> (2 * n) == 0
            same = len({bit(y, j) for j in range(n, 2*n)}) == 1
            pins = all(bit(y, i) for i in range(1, n))
            assert (y in new[0]) == (common and same)
            assert (y in new[1]) == (common and pins)
    return new, inv, reads, uses


def residuals(mask, values):
    # Only nonzero entries stored. Include the empty row iff present.
    rows = defaultdict(set)
    for x, v in values.items():
        rows[x & mask].add((x & ~mask, v))
    return len({frozenset(r) for r in rows.values()}) + (len(rows) < 1 << mask.bit_count())


def observables(u, v, answers):
    return ({x: 1 for x in u}, {x: 1 for x in v},
            {x: (x in u) + 2 * (x in v) for x in u | v},
            {x: 1 for x in u ^ v}, {x: 1 for x in answers})


def widths(m, sets, affine):
    # Every subset as a prefix. Optimize each observable separately by DP.
    values = observables(*sets)
    best = []
    for mask in range(1 << m):
        cut = [residuals(mask, table) for table in values]
        u, v, pair, xor, ans = cut
        assert xor <= pair and ans <= 2 * pair and pair <= u * v
        if affine:
            count = []
            for table, size in zip(values[:2], (u, v)):
                distinct = len({x & mask for x in table})
                count.append(size - (distinct < 1 << mask.bit_count()))
            assert all(t > 0 and t & (t - 1) == 0 for t in count)
            assert max(count) - 3 <= 4 * ans and pair <= (4 * ans + 4) ** 2
        prev = [best[mask ^ (1 << i)] for i in range(m) if bit(mask, i)]
        best.append([max(w, min((p[k] for p in prev), default=0))
                     for k, w in enumerate(cut)])
    return best[-1]


def splice(n, edges, side, forward, inv, reads, uses, allowed, blocks):
    """Check packing against boxes on three blocks, triangles on two."""
    m = len(reads)
    keys = []
    cuts = [sum(blocks[:i]) for i in range(1, len(blocks))]
    for cut in cuts:
        suffix = defaultdict(set)
        for y in allowed:
            suffix[y & cut].add(y & ~cut)
        keys.append({x: frozenset(row) for x, row in suffix.items()})
    coords = range(1, m)
    pairs = list(combinations(coords, 2))
    data = {k: edges[k-1][side] for k in coords}
    other = {k: edges[k-1][1-side] for k in coords}
    off = {k: int(edges[k-1][0] == 0) for k in coords}
    needs = {k: {data[f] for j in uses[k] for f in reads[j] if f} for k in coords}
    assert all(data[k] in needs[k] for k in coords)
    s = 2 * max(map(len, reads)) * max(map(len, uses))
    enc = [forward[layer(edges, side, z)] for z in range(1 << n)]
    pins = set()
    rounds = checked = 0
    while True:
        domain = [z for z in range(1 << n) if all(not bit(z, i) for i in pins)]
        taken, packing = set(), []
        for i, j in pairs:
            if data[i] != data[j]:
                continue
            support = (needs[i] | needs[j]) - pins
            # Bits outside these queries can be zeroed when testing failure.
            mask = sum(1 << k for k in uses[i] | uses[j])
            choices = [{enc[z] & b & mask: z for z in domain} for b in blocks]
            bad = next((parts for parts in product(*choices)
                        if bit(inv[sum(parts)], i) ^ off[i] ^ bit(inv[sum(parts)], j) ^ off[j]),
                       None)
            if bad is not None:
                assert 1 <= len(support) <= s - rounds
                if taken.isdisjoint(support):
                    witnesses = [d[w] for d, w in zip(choices, bad)]
                    packing.append((support, witnesses))
                    taken.update(support)
        if not packing:
            return rounds, checked, pins, needs
        if 4 * len(pins) < n:
            i, j = next((i, j) for i, j in pairs
                        if other[i] == other[j] and pins.isdisjoint([data[i], data[j]]))
            frozen = (needs[i] | needs[j]) - pins
            values = {data[i]: 1 ^ off[i], data[j]: off[i]}
            keep = [(t, w) for t, w in packing if t.isdisjoint(frozen)]
            assert len(packing) - len(keep) <= len(frozen) <= s
            boxes = defaultdict(list)
            for z in domain:
                if all(bit(z, k) == values.get(k, 0) for k in frozen):
                    y = enc[z]
                    assert y in allowed
                    key = tuple(d[y & c] for d, c in zip(keys, cuts))
                    boxes[key].append(z)
            assert boxes
            for group in boxes.values():
                for t, _ in keep:
                    patterns = {z & sum(1 << k for k in t) for z in group}
                    assert len(patterns) < 1 << len(t)
                    checked += len(blocks) == 3
            if len(blocks) == 2 and keep:
                words = []
                for z in range(1 << len(keep)):
                    labels = values.copy()
                    for k, (t, w) in enumerate(keep):
                        labels.update({v: bit(w[1 - bit(z, k)], v) for v in t})
                    words.append(enc[pack(labels.get(v, 0) for v in range(n))])
                for i, row in enumerate(words):
                    assert row in allowed
                    for col in words[:i]:
                        assert ((row & blocks[0]) | (col & blocks[1])) not in allowed
                checked += 1
        pins.update(taken)
        rounds += 1
        assert rounds <= s


def tree_splices(n, edges, side, forward, inv, reads, uses, allowed):
    blocks = [pack(i % 3 == r for i in range(len(reads))) for r in range(3)]
    args = n, edges, side, forward, inv, reads, uses, allowed
    rounds, missing, _, needs = splice(*args, blocks)
    pins, triangles = set(), 0
    # The first and last blocks are child components of the middle part.
    for child in (0, 2):
        first = blocks[child]
        _, count, pinned, _ = splice(*args, [first, sum(blocks) ^ first])
        pins.update(pinned)
        triangles += count
    enlarged = set(pins)
    for v in pins:
        chosen = next(k for k, e in enumerate(edges, 1) if e[side] == v)
        enlarged.update(needs[chosen])
    # These maps leave colour unchanged.
    assert uses[0] == reads[0] == {0}
    enc = [forward[layer(edges, side, z)] for z in range(1 << n)]
    base = {w for z, w in enumerate(enc) if all(not bit(z, i) for i in enlarged)}
    legal = {w for z, w in enumerate(enc) if all(not bit(z, i) for i in pins)}
    mixed = base
    for child in (0, 2):
        cut = blocks[child]
        mixed = {(x & ~cut) | (y & cut) for x in mixed for y in base}
        assert mixed <= legal
    return rounds, missing, triangles


def cycle_cut(n):
    edges = example(n, False)
    u, v = ({layer(edges, side, z) for z in range(1 << n)} for side in (0, 1))
    values = observables(u, v, (u ^ v) - {0})
    bad = [residuals((2 << n) - 1, t) for t in values]
    assert 2 * bad[-1] >= (1 << n) - 3
    good = [residuals(1, t) for t in values]
    mask = 1
    for i in range(n):
        for k in (1 + i, 1 + n + i):
            mask |= 1 << k
            good = [max(w, residuals(mask, t)) for w, t in zip(good, values)]
    assert good[2] <= 25 and good[-1] <= 50
    print("cycle", n, "matching cut", bad, "alternating scan", good)


def controls():
    # Bit order (c,t,y,a,b). Add a swap to both proposals.
    for both in (False, True):
        def move(x, successor):
            c, t, _, a, b = map(lambda i: bit(x, i), range(5))
            return pack([c if both else 0, t, 1 - t if successor else 0, b, a])

        s, p = ([move(x, f) for x in range(32)] for f in (True, False))
        u, v, answers = mutual(s, p)
        assert {x & 1 for x in answers} == ({0, 1} if both else {0})
        assert {x & 1 for x in (u - v - {0})} == ({0, 1} if both else {0})
        internal = u & v
        assert internal and all(s[s[x]] == x for x in internal)
        assert {s[x] == x for x in internal} == {True, False}
        assert len(answers) == (15 if both else 7)
    for end in (0, 1):
        s = [pack([1, x & 1, end]) for x in range(8)]
        p = [bit(x, 1) for x in range(8)]
        u, v, answers = mutual(s, p)
        assert {x & 1 for x in answers} == {1}
        assert len(answers) == 1 + 2 * end and len(u & v) == 1 - end


def main():
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    controls()
    example(4096)
    cycle_cut(10)
    print("n map | optimal U V pair xor allowed | maximum rounds, missing-pattern tests")
    missing = triangles = 0
    for n in (3, 4, 5):
        edges = example(n)
        s, p = proposals(n, edges)
        m = len(edges) + 1
        assert all(max(map(len, supports(m, f))) == 1 for f in (s, p))
        old = mutual(s, p)
        u, v, answers = old
        for side in (0, 1):
            assert old[side] == {layer(edges, side, z) for z in range(1 << n)}
        assert len(u & v) == 2 and s[0] in u & v
        assert len(answers) == (2 << n) - 5 and not any(x & 1 for x in answers)
        for name, forward, a, b in tables(n, edges):
            new, inv, reads, uses = renamed(n, name, forward, a, b, s, p, old)
            opt = widths(m, new, name not in ("and", "gate"))
            tests = [tree_splices(n, edges, side, forward, inv, reads, uses, new[2])
                     for side in (0, 1)]
            count = sum(t[1] for t in tests)
            missing += count
            triangles += sum(t[2] for t in tests)
            print(n, name, *opt, "|", max(t[0] for t in tests), count)
    assert missing > 0 and triangles > 0
    print("nontrivial triangles checked", triangles)
    print("balanced, mixed and red controls passed, missing patterns checked", missing)


if __name__ == "__main__":
    main()
