"""Finite tests for the two cutwidth claims. Run with Python assertions on."""

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product


def cells():
    # A table of all 16 assignments on three required cells and a spare.
    mask = 2**16 - 1
    xs = [sum(((r >> i) & 1) << r for r in range(16)) for i in range(4)]
    labels = [(x ^ c, j) for j, x in enumerate(xs + [0]) for c in (0, mask)]
    tested = inactive = active = 0
    for triple in product(labels, repeat=3):
        for c, d in product((0, mask), repeat=2):
            tested += 1
            a, b, h = triple
            host = a[0] ^ b[0] ^ h[0] ^ c
            source = xs[0] ^ xs[1] ^ xs[2] ^ d
            if host & ~source:
                continue
            mult = Counter(j for _, j in triple)
            if host:
                active += 1
                assert host == source and sorted(mult) == [0, 1, 2]
            else:
                inactive += 1
                assert not any(mult[j] % 2 for j in range(4))
    assert inactive and active
    print("stars tested, zero, equal:", tested, inactive, active)

    for m in (2, 3):
        offers = list(product(range(2), range(m)))
        hits = [(e, i, f, j) for (e, i), (f, j) in product(offers, repeat=2)
                if all(x[e] == i or x[f] == j for x in product(range(m), repeat=2))]
        assert len(hits) == (4 if m == 2 else 0)
        assert all(e == f and i != j for e, i, f, j in hits)
        print("alphabet, unavoidable ordered offers:", m, len(hits))


K4 = list(combinations(range(4), 2))


def symbolic():
    """A fixed test instance with three identical disjoint odd components.
    Compute one representative, duplicate its defect list threefold, and add
    a silent K4. Bit zero is the affine constant, the next 18 bits are cells.
    All wire slots are fixed before evaluating any address vector.
    """
    rows = list(product(range(3), repeat=6))
    degree, wires, roots = Counter(), [], {}
    leaf = []
    next_id = 0

    def wire(a, b, slot0, slot1, rows1):
        assert a != b and slot0 >> 1 in symbols and slot1 >> 1 in symbols
        degree[a] += 1
        degree[b] += 1
        wires.append((a, b, slot0, slot1, rows1))

    def cell(e, i):
        return 2 << (3*e+i)

    symbols = {0} | {1 << i for i in range(18)}
    for x in rows:
        v = next_id
        roots[x] = v
        next_id += 5
        on = {x}
        # Split edge 01. Only its half incident with 0 is complemented.
        wire(v, v+4, 0, cell(0, x[0]) ^ 1, on)
        wire(v+4, v+1, 0, cell(0, x[0]), on)
        for e, (u, w) in enumerate(K4[1:], 1):
            wire(v+u, v+w, 0, cell(e, x[e]), on)
        leaf.append((v+4, on))

    # Join the split vertices to a trivalent tree with a charged center.
    parts = deque(leaf)
    while len(parts) > 3:
        u, a = parts.popleft()
        v, b = parts.popleft()
        wire(u, next_id, 0, 1, a)
        wire(v, next_id, 0, 1, b)
        parts.append((next_id, a | b))
        next_id += 1
    center = next_id
    for u, a in parts:
        wire(u, center, 0, 1, a)
    size = center + 1

    # Additional even K4. A triangle reads an off-address literal twice at
    # each of its vertices. Its size is the girth. Two slots suffice here.
    for u, v in K4:
        if v < 3:
            wire(size+u, size+v, cell(0, 0), cell(0, 1),
                 {x for x in rows if x[0] == 0})
        else:
            wire(size+u, size+v, 0, 0, set())
    assert len({tuple(sorted(w[:2])) for w in wires}) == len(wires)
    assert len(degree) == size+4 and set(degree.values()) == {3}
    assert any(len(on) == 1 for *_, on in wires)
    changed = 0
    for x in rows:
        out = [0] * (size+4)
        out[center] = 1
        for u, v, a, b, on in wires:
            val = b if x in on else a
            out[u] ^= val
            out[v] ^= val
        active = {w: c for w, c in enumerate(out) if c}
        expected = [1, 0, 0, 0]
        for e, (u, v) in enumerate(K4):
            expected[u] ^= cell(e, x[e])
            expected[v] ^= cell(e, x[e])
        assert active == {roots[x]+i: b for i, b in enumerate(expected)}
        assert all(w < size for w in active)
        # Decoder on each layer sends its first four vertices to 0..3.
        # All remaining vertices can decode to 0, since their flags vanish.
        assert Counter(w % 5 for w in list(active)*3) == Counter({i: 3 for i in range(4)})
        for e in range(6):
            y = x[:e] + ((x[e]+1) % 3,) + x[e+1:]
            assert roots[y] != roots[x]
            changed += 1
    # One singleton selector (the first wire) responds to every coordinate.
    zero = (0,)*6
    assert zero in wires[0][-1] and all(
        zero[:e]+(1,)+zero[e+1:] not in wires[0][-1] for e in range(6))
    print("rows, single-coordinate changes, total host vertices:", len(rows), changed, 3*size+4)


def cuts(edges):
    """For every deletion mask verify DFS completion at each prefix."""
    n = len(edges)
    vertices = set(range(2*n//3))
    assert Counter(v for e in edges for v in e) == Counter({v: 3 for v in vertices})

    def crossing(part):
        return sum((u in part) != (v in part) for u, v in edges)

    half = len(vertices)//2
    alpha = min(Fraction(crossing(set(part)), k)
                for k in range(1, half+1) for part in combinations(vertices, k))
    assert alpha > 0 and 3*half == n
    cases = 0
    for mask in range(1 << n):
        adj = [set() for _ in vertices]
        for i, (u, v) in enumerate(edges):
            if not mask >> i & 1:
                adj[u].add(v)
                adj[v].add(u)
        seen, done, stack = set(), set(), []
        assert crossing(done) == 0

        def visit(u):
            nonlocal cases
            if stack:
                assert u in adj[stack[-1]]
            seen.add(u)
            stack.append(u)
            for v in sorted(adj[u]):
                if v not in seen:
                    visit(v)
            assert stack.pop() == u
            done.add(u)
            assert set(stack) == seen - done
            assert all(adj[v] <= seen for v in done)
            width = crossing(done)
            assert width <= mask.bit_count() + 3*len(stack)
            if len(done) == half:
                assert width >= alpha*n/3
            cases += 1

        for u in sorted(vertices):
            if u not in seen:
                visit(u)
        assert done == vertices and not stack
    print("source edges, expansion, masks, nonempty prefixes:", n, alpha, 1 << n, cases)


def bridge_graph():
    half = K4[1:] + [(0, 4), (1, 4)]
    return half + [(u+5, v+5) for u, v in half] + [(4, 9)]


def distances(adj, start):
    d = {start: 0}
    todo = deque([start])
    while todo:
        u = todo.popleft()
        for v in adj[u]:
            if v not in d:
                d[v] = d[u]+1
                todo.append(v)
    return d


def core_test(g):
    """Subdivided K4, two cycles joined by a bridge path, isolated cycle.
    Add a branching fringe. Loops in this description are long simple cycles.
    """
    adj = {v: set() for v in range(7)}

    def add(u, v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)

    def path(u, v, length):
        for _ in range(length-1):
            w = len(adj)
            adj[w] = set()
            add(u, w)
            u = w
        add(u, v)
        return u

    for i, (u, v) in enumerate(K4):
        path(u, v, (g+2)//3 + i % 2)
    path(4, 4, g)
    path(4, 5, g+1)
    path(5, 5, g+2)
    a = path(6, 6, g)
    old = set(adj)
    b = len(adj)
    adj.update({i: set() for i in range(b, b+3)})
    path(a, b, g+3)
    path(b, b+1, 2)
    path(b, b+2, 3)
    assert max(map(len, adj.values())) == 3
    least = len(adj)
    for u in adj:
        for v in tuple(adj[u]):
            if u < v:
                adj[u].remove(v)
                adj[v].remove(u)
                d = distances(adj, u)
                if v in d:
                    least = min(least, 1+d[v])
                add(u, v)
    assert least == g
    core = set(adj)
    while fringe := {u for u in core if len(adj[u] & core) < 2}:
        core -= fringe
    assert core == old
    sub = {u: adj[u] & core for u in core}
    edges = [(u, v) for u in core for v in sub[u] if u < v]
    j = sum(len(sub[u]) == 3 for u in core)
    assert j == 6 == 2*(len(edges)-len(core))
    r = (g-3)//10
    assert 8*r+2 < g <= 12*(r+1)
    for order in (sorted(core), sorted(core, reverse=True),
                  sorted(core, key=lambda v: (v % 5, -v))):
        centers, covered, balls = {}, set(), set()
        for v in order:
            if v in covered:
                continue
            d = distances(sub, v)
            centers[v] = d
            covered.update(w for w in d if d[w] <= 2*r)
            small = {w for w in d if d[w] <= r}
            assert len(small) >= r+1 and balls.isdisjoint(small)
            balls.update(small)
        assert covered == core and g*len(centers) <= 12*len(edges)
        part = {u: min(centers, key=lambda c: centers[c].get(u, len(core))) for u in core}
        for u, c in part.items():
            assert centers[c][u] <= 2*r
            if u != c:
                assert any(part[v] == c and centers[c][v] < centers[c][u] for v in sub[u])
        outside = [tuple(sorted((part[u], part[v]))) for u, v in edges if part[u] != part[v]]
        assert len(outside) == len(set(outside))
        assert len(edges)-len(outside) == len(core)-len(centers)
        assert j <= len(centers)**2


def controls():
    # At girth exactly 8r+2 the two radius-2 parts of this 10-cycle
    # can have parallel links. The strict inequality matters.
    cycle = {u: {(u-1) % 10, (u+1) % 10} for u in range(10)}
    d = [distances(cycle, c) for c in (0, 5)]
    part = [int(d[1][u] < d[0][u]) for u in range(10)]
    assert max(min(d[0][u], d[1][u]) for u in range(10)) == 2
    assert sum(part[i] != part[i-1] for i in range(10)) == 2

    # A partial traversal of the same physical chain may shift BOTH
    # chosen offsets. Enter at position 5 by a different prefix [1].
    chain = [1, 2, 3, 4, 3, 2, 3, 4, 5]
    windows = []
    for start in (0, 5):
        q = chain.index(4, start)
        p = max(i for i in range(start, q) if chain[i] == 2)
        windows.append((p, q))
    assert windows == [(1, 3), (5, 7)]

    # Enumerate selections of one cell in a path and in a cycle.
    for g in range(3, 18):
        full = (1 << g)-1
        assert all(((s << 1) ^ s) != 0 for s in range(1, 1 << (g-1)))
        even = [s for s in range(1 << g) if s == ((s << 1) & full) | (s >> (g-1))]
        assert even == [0, full]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    cells()
    symbolic()
    for edges in (K4, list(product(range(3), range(3, 6))), bridge_graph()):
        cuts(edges)
    for girth in (3, 12, 13, 22, 23, 43, 53, 103):
        core_test(girth)
    controls()
    print("24 core packings and boundary controls passed")
