"""Replay the closed-port projection. Only Python's standard library is needed.

All Alice possibilities for a single leaf are bit sets. For each fixed choice of
formula branches Bob's table entries are affine forms represented by an integer
mask (bit zero is the constant). A zero identity checks all tables at once.
"""
from collections import defaultdict, deque
from itertools import combinations, product

# K4 with edge 01 subdivided at 4, two addresses. Charge only vertex 4.
OLD = [(0, 4), (1, 4)] + list(combinations(range(4), 2))[1:]
INC = [[i for i, e in enumerate(OLD) if w in e] for w in range(5)]
ROWS = 1 << len(OLD)
ALL = (1 << ROWS) - 1


def patterns(tree, positive):
    """Active leaves at each canonical generator of the given sign."""
    if isinstance(tree, int):
        return [1 << tree]
    op, x, y = tree
    a, b = patterns(x, positive), patterns(y, positive)
    if (op == "and") == positive:
        return [i | j for i, j in product(a, b)]
    return a + b


class Guest:
    def __init__(self, tree):
        self.n = 0
        self.edges = []
        self.ports = {}
        self.count = 0
        self.source = self.vertex()
        self.formula(tree, self.source)

    def vertex(self):
        self.n += 1
        return self.n - 1

    def formula(self, tree, parent):
        if isinstance(tree, int):
            return self.leaf(tree, parent)
        _, x, y = tree
        w = self.vertex()
        leaves = self.formula(x, w) | self.formula(y, w)
        self.edges.append((parent, w, (leaves, ALL, 1)))
        return leaves

    def leaf(self, j, parent):
        assert self.count == j
        self.count += 1
        data = defaultdict(list)
        charge = []
        forms = {}
        for w, indices in enumerate(INC):
            for u in product((0, 1), repeat=len(indices)):
                center = self.vertex()
                hit = sum(1 << a for a in range(ROWS)
                          if tuple((a >> e) & 1 for e in indices) == u)
                bad = int(w == 4)
                for e, h in zip(indices, u):
                    data[e, h, w].append((center, hit))
                    var = 1 << (1 + 2 * (len(OLD) * j + e) + h)
                    forms[e, h] = var
                    bad ^= var
                if w == 4:
                    charge.append((center, hit))
                self.ports[center] = (j, hit, bad)

        def make(entries, form):
            node = self.vertex()
            if len(entries) == 1:
                children = entries
            else:
                half = len(entries) // 2
                children = [make(entries[:half], form), make(entries[half:], form)]
            union = 0
            for child, mask in children:
                assert not union & mask
                self.edges.append((node, child, (1 << j, mask, form)))
                union |= mask
            return node, union

        for (e, h), form in forms.items():
            (a, ra), (b, rb) = [make(data[e, h, w], form) for w in OLD[e]]
            assert ra == rb
            self.edges.append((a, b, (1 << j, ra, form)))
        root, rows = make(charge, 1)
        assert rows == ALL
        self.edges.append((parent, root, (1 << j, ALL, 1)))
        return 1 << j


def host(g):
    """Subdivide some edges, then give every unused incidence its own core vertex.

    The small cubic core is a cycle plus opposite pairs. The structural test
    uses no expansion estimate on this finite graph.
    """
    edges = []
    n = g.n
    for i, (u, v, signal) in enumerate(g.edges):
        if i % 5 == 0:
            edges.append((u, n, signal))
            u, n = n, n + 1
        edges.append((u, v, signal))
    degree = [0] * n
    for u, v, _ in edges:
        degree[u] += 1
        degree[v] += 1
    assert min(degree) >= 1 and max(degree) <= 3
    stubs = [u for u in range(n) for _ in range(4 - degree[u])]
    r = len(stubs)
    assert r >= 4 and r % 2 == 0
    off = (0, 0, 0)
    for i, u in enumerate(stubs):
        edges.append((u, n + i, off))
        edges.append((n + i, n + (i + 1) % r, off))
        if i < r // 2:
            edges.append((n + i, n + i + r // 2, off))
    inc = [[] for _ in range(n + r)]
    pairs = set()
    for e, (u, v, _) in enumerate(edges):
        key = tuple(sorted((u, v)))
        assert u != v and key not in pairs
        pairs.add(key)
        inc[u].append(e)
        inc[v].append(e)
    assert all(len(es) == 4 for es in inc)
    return inc, edges


def correction(inc, edges, source, charged):
    """Produce a mask by sending odd differences up a spanning tree."""
    todo = deque([source])
    parent = {source: None}
    while todo:
        v = todo.popleft()
        for e in inc[v]:
            i, j, _ = edges[e]
            u = i ^ j ^ v
            if u not in parent:
                parent[u] = v, e
                todo.append(u)
    assert len(parent) == len(inc)
    odd = set(charged) ^ {source}
    mask = [0] * len(edges)
    for u in reversed(parent):
        if u in odd:
            v, e = parent[u]
            mask[e] = 1
            odd ^= {u, v}
    assert not odd
    return mask


def row_cover(inc, edges, g, active):
    """For each vertex, all local tuples reachable on the row side."""
    reach = defaultdict(set)
    for w, es in enumerate(inc):
        signals = [edges[e][2] for e in es]
        # After formula choices, the varying data at one host vertex
        # depend on at most one leaf. A shared 128-bit row index suffices.
        owners = {bank for bank, bits, _ in signals if bits not in (0, ALL)}
        assert len(owners) <= 1 and all(x.bit_count() == 1 for x in owners)
        designated = None
        if w in g.ports:
            designated = sum(1 << i for i, (bank, _, _) in enumerate(signals) if bank)
            assert designated.bit_count() == 3
        for chosen in active:
            partition = {0: ALL}
            for i, (bank, bits, _) in enumerate(signals):
                mask = bits if chosen & bank else 0
                step = {}
                for prev, rows in partition.items():
                    if rows & mask:
                        step[prev | (1 << i)] = rows & mask
                    if rows & ~mask:
                        step[prev] = rows & ~mask
                partition = step
            reach[w].update(partition)
            if designated is not None:
                j, hit, _ = g.ports[w]
                assert partition.get(designated, 0) == (hit if chosen >> j & 1 else 0)
        if designated is not None:
            assert designated in reach[w]
    return reach


def column_check(g, inc, edges, reach, active, charged, mask):
    """Compare the literal or constant with Bob's row-independent table word."""
    bad_fixed = bad_active = bad_idle = tests = 0
    for w, es in enumerate(inc):
        pattern = sum(1 << i for i, e in enumerate(es) if edges[e][2][0])
        base = int(w in charged)
        for e in es:
            base ^= mask[e]
        # Unreached tuples are wired to zero and require no comparison.
        for tup in reach[w]:
            for chosen in active:
                err = base
                for i, e in enumerate(es):
                    bank, _, form = edges[e][2]
                    if tup >> i & 1 and bank & chosen:
                        err ^= form
                tests += 1
                if w in g.ports and tup == pattern:
                    j, _, source_err = g.ports[w]
                    if chosen >> j & 1:
                        bad_active += err != source_err
                    else:
                        bad_idle += err != 0
                else:
                    bad_fixed += err != 0
    return (bad_fixed, bad_active, bad_idle), tests


def formula(level, first=0):
    if not level:
        return first
    mid = first + (1 << level) - 1
    return ("or", ("and", formula(level - 1, first), mid),
            formula(level - 1, mid + 1))


def verify(level):
    tree = formula(level)
    g = Guest(tree)
    assert len(g.ports) == 36 * ((1 << (level + 1)) - 1)
    inc, edges = host(g)
    pos = patterns(tree, True)
    neg = patterns(tree, False)
    assert all((a & b).bit_count() == 1 for a, b in product(pos, neg))
    reach = row_cover(inc, edges, g, pos)
    checks = 0
    for charged in ({g.source}, {len(inc) - 1}, {2, g.n, len(inc) - 1}):
        m = correction(inc, edges, g.source, charged)
        bad, count = column_check(g, inc, edges, reach, neg, charged, m)
        assert bad == (0, 0, 0)
        checks += count
    # Falsification controls. Omit the correction, then activate inactive
    # Bob leaves by pretending every leaf was selected in his encoding.
    wrong, _ = column_check(g, inc, edges, reach, neg, charged, [0] * len(edges))
    assert wrong[0] > 0
    if level:
        mutated = [(u, v, ((1 << g.count) - 1 if b and b.bit_count() == 1 else b, a, y))
                   for u, v, (b, a, y) in edges]
        wrong, _ = column_check(g, inc, mutated, reach, neg, charged, m)
        assert wrong[2] > 0
    print(f"k={level} leaves={g.count} v={len(inc)} P={16*len(inc)} "
          f"literal_ports={len(g.ports)} row_choices={len(pos)} "
          f"column_choices={len(neg)} identities={checks}")


if __name__ == "__main__":
    for depth in range(3):
        verify(depth)
