"""Direct port projection on two adjacent pieces of a small split host.

No graph search for hard instances. The square and six-cycle replace the two
asymptotic skeletons. Rows use bit sets and columns use formal linear forms.
Run under Python 3.12+ without -O.
"""
from collections import defaultdict, deque
from functools import reduce
from itertools import product
from operator import xor


Q = 3
L = 4
N = 4
J = 3000
R = 18012


def cycle(ring):
    return list(zip(ring, ring[1:] + ring[:1]))


def build():
    vertices = []
    adj = []
    edges = []
    trees = []

    def vertex(owner):
        vertices.append(owner)
        adj.append({})
        return len(vertices) - 1

    def join(x, y):
        assert x != y and y not in adj[x]
        adj[x][y] = adj[y][x] = len(edges)
        edges.append((x, y))

    def tree(a, b, label):
        # Binary halves, then a single join. A singleton half is itself a leaf.
        leaves = a + b
        begin = len(adj)
        first = len(edges)

        def half(side):
            assert len({vertices[x] for x in side}) == 1
            todo = deque(side)
            while len(todo) > 1:
                z = vertex(vertices[todo[0]])
                join(todo.popleft(), z)
                join(todo.popleft(), z)
                todo.append(z)
            return todo[0]

        join(half(a), half(b))
        assert len(adj) - begin == len(leaves)-2
        trees.append((label, leaves, range(begin, len(adj)), range(first, len(edges))))

    source = [edge for i in range(N) for edge in cycle(list(range(L*i, L*i+L)))]
    source += [(i*L+1, j*L+2) for i, j in cycle(list(range(N)))]
    sockets = defaultdict(list)
    for e, (u, w) in enumerate(source):
        sockets[u].append(e)
        sockets[w].append(e)

    tuples = {}
    cells = defaultdict(list)
    at = defaultdict(list)
    for u in sorted(sockets):
        for z in product(range(Q), repeat=len(sockets[u])):
            x = vertex(u // L)
            tuples[x] = u, dict(zip(sockets[u], z))
            at[u].append(x)
            for e, v in tuples[x][1].items():
                cells[u, e, v].append(x)
    for e, (u, w) in enumerate(source):
        for v in range(Q):
            tree(cells[u, e, v], cells[w, e, v], (e, v))
    anchors = {}
    for i in range(N):
        anchors[i] = vertex(i)
        tree(at[L*i], [anchors[i]], (None, i))

    guests = len(vertices)
    requests = sum(4-len(a) for a in adj)
    assert requests == 1040
    for _ in range((R-requests-12)//4):
        vertex(N)
    for _ in range(2):
        join(vertex(N+1), vertex(N+1))
    order = sorted(range(len(vertices)), key=vertices.__getitem__)
    req = [x for x in order for _ in range(4-len(adj[x]))]
    assert len(req) == R and set(req[:requests]) == set(range(guests))
    rings = [[vertex(N+2) for _ in range(J+2)] for _ in range(R//(J+1))]
    for ring in rings:
        for x, y in cycle(ring):
            join(x, y)
        for x, y in zip(ring[2:2+J//2], ring[2+J//2:]):
            join(x, y)
    for a, b in cycle(rings):
        join(a[1], b[0])
    core = sum(rings, [])
    assert len(core) == len(req) and requests < len(rings[0])
    for x, y in zip(req, core):
        join(x, y)
    assert len(vertices)//(10*(4*L+2)*Q**3) == N
    assert all(len(a) == 4 for a in adj)
    assert len(edges) == 2*len(vertices)
    return adj, edges, source, tuples, trees, anchors, core[0]


def verify():
    adj, edges, source, tuples, trees, anchors, charge = build()
    def block(u):
        return u // (2*L)

    local = {i: [e for e, (u, w) in enumerate(source) if block(u) == block(w) == i]
             for i in range(2)}
    assert len(local[0]) == len(local[1]) == 9
    # A cell has one bit set per local row selecting it. The two row indices
    # are independent. At each nonconstant vertex we use just one block.
    nrows = Q**9
    full = (1 << nrows)-1
    mask = {}
    symbols = {}
    for es in local.values():
        for j, e in enumerate(es):
            length = Q**j
            stride = full // ((1 << (Q*length))-1)
            for v in range(Q):
                mask[e, v] = (stride * ((1 << length)-1)) << (length*v)
                symbols[e, v] = 1 << (1+Q*j+v)
    active = {}
    tokens = {}
    for x, (u, z) in tuples.items():
        if any(v for e, v in z.items() if e not in local[block(u)]):
            continue
        parts = [(e, v) for e, v in z.items() if e in local[block(u)]]
        active[x] = full
        for p in parts:
            active[x] &= mask[p]
        tokens[x] = reduce(xor, (symbols[p] for p in parts), int(u % (2*L) == 0))

    slopes = [0] * len(edges)
    rows = [0] * len(edges)
    owner = {}
    ports = [{frozenset(): None} for _ in adj]
    branches = defaultdict(set)
    used_anchors = set()
    for (e, v), leaves, ints, es in trees:
        if e is None:
            if v % 2:
                continue
            i, label = v//2, 1
            used_anchors.add(anchors[v])
        else:
            i = block(source[e][0])
            if e not in local[i]:
                continue
            label = symbols[e, v]
        for x in [*leaves, *ints]:
            assert owner.setdefault(x, i) == i
        # Edge order is bottom up on each half. At the join the two
        # parities must agree separately for every assignment.
        partial = {x: full if x in used_anchors else active.get(x, 0) for x in leaves}
        for f in es:
            x, y = edges[f]
            slopes[f] = label
            if x in active:
                branches[x].add(f)
            if y in active:
                branches[y].add(f)
            rows[f] = partial[x]
            partial[y] = partial.get(y, 0) ^ rows[f]
        assert partial[y] == 0
        for x in ints:
            star = [a for a in adj[x].values() if a in es]
            assert len(star) == 3
            ports[x] = {frozenset(a for a, b in zip(star, bits) if b): None
                        for bits in product(range(2), repeat=3) if sum(bits) % 2 == 0}
    for x in active:
        assert 2 <= len(branches[x]) <= 3
        ports[x][frozenset(branches[x])] = x
    for x in used_anchors:
        f, = (f for f in adj[x].values() if slopes[f])
        ports[x] = {frozenset([f]): None}
    assert len(active) == sum(1 for p in ports for token in p.values() if token is not None)

    # All enabled settings above are fixed before checking either side.
    for x, p in enumerate(ports):
        good = 0
        for addr, token in p.items():
            match = full if token is None else active[token]
            for f in adj[x].values():
                if rows[f]:
                    assert owner[edges[f][0]] == owner[edges[f][1]] == owner[x]
                match &= rows[f] if f in addr else full ^ rows[f]
            good |= match
        assert good == full

    parent = {charge: None}
    queue = deque([charge])
    while queue:
        u = queue.popleft()
        for x, f in adj[u].items():
            if x not in parent:
                parent[x] = u, f
                queue.append(x)
    assert len(parent) == len(adj)
    tests = 0
    for i in range(2):
        offsets = [0] * len(edges)
        u = anchors[2*i]
        while u != charge:
            u, f = parent[u]
            offsets[f] = 1
        # The constant monomial is bit 0. Every other bit represents a
        # separate table cell. Check ALL enabled ports, including unselected
        # tuples, constant ports and every port the other block can enable.
        for x, p in enumerate(ports):
            base = reduce(xor, (offsets[f] for f in adj[x].values()), int(x == charge))
            for addr, token in p.items():
                defect = reduce(xor, (slopes[f] for f in addr if owner.get(x) == i), base)
                required = tokens[token] if owner.get(x) == i and token is not None else 0
                assert defect == required
                tests += 1
    print("vertices", len(adj), "ports", 16*len(adj), "permission wires", len(active))
    print("joint coherent rows", nrows**2, "column forms tested", tests,
          "independent tables per tested block", 2**(Q*9))


if __name__ == "__main__":
    assert __debug__
    verify()
