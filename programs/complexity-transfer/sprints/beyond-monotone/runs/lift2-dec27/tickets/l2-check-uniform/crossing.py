"""An independent finite incidence check. Python 3.12+, standard library only."""
from collections import defaultdict, deque
from itertools import combinations, product

POINTS = range(8)
# An irregular cube. The two extra diagonals do not affect the subcube test.
F = [(x, x ^ bit) for bit in (1, 2, 4) for x in POINTS if x < x ^ bit]
F += [(0, 3), (1, 6)]
L = 5


def anchors(plan):
    """Blocks of a partition. The set bits of plan are the fixed positions."""
    return [frozenset(i for i in POINTS if i & plan == key)
            for key in sorted({j & plan for j in POINTS})]


def padding(delta):
    # One extra edge costs 8, inverse of 8 modulo 5 is 2.
    b = 2 * delta % 5
    a = (delta - 8*b) // 5
    assert a >= 0 and 5*a + 8*b == delta
    return a, b


class Graph:
    def __init__(self):
        self.adj = []
        self.edges = []

    def vertex(self):
        self.adj.append({})
        return len(self.adj) - 1

    def join(self, i, j):
        assert i != j and j not in self.adj[i]
        self.adj[i][j] = self.adj[j][i] = len(self.edges)
        self.edges.append((i, j))

    def cycle(self, ring):
        for x, y in zip(ring, ring[1:] + ring[:1]):
            self.join(x, y)

    def tree(self, leaves):
        """Merge pairs in queue order. Save paths to a common center."""
        begin = len(self.adj)
        todo = deque(leaves)
        parent = {}
        while len(todo) > 3:
            p = self.vertex()
            for _ in range(2):
                x = todo.popleft()
                parent[x] = p
                self.join(x, p)
            todo.append(p)
        assert len(todo) == 3
        root = self.vertex()
        for x in todo:
            parent[x] = root
            self.join(x, root)
        assert len(self.adj) - begin == len(leaves) - 2
        paths = {}
        for leaf in leaves:
            x, walk = leaf, set()
            while x != root:
                walk.add(self.adj[x][parent[x]])
                x = parent[x]
            paths[leaf] = walk
        return set(range(begin, len(self.adj))), paths

    def boundary(self, ids):
        odd = set()
        for i in ids:
            odd.symmetric_difference_update(self.edges[i])
        return odd

    def reach(self, root, inside):
        parent = {root: None}
        queue = deque([root])
        while queue:
            x = queue.popleft()
            for y, f in self.adj[x].items():
                if y in inside and y not in parent:
                    parent[y] = x, f
                    queue.append(y)
        return parent


def build(q):
    source, host = Graph(), Graph()
    rings = [[source.vertex() for _ in range(L)] for _ in POINTS]
    for ring in rings:
        source.cycle(ring)
    available = [deque(r[1:]) for r in rings]
    for i, j in F:
        source.join(available[i].popleft(), available[j].popleft())
    cells, tuples, ports = defaultdict(list), {}, {}
    for u, adj in enumerate(source.adj):
        ports[u] = tuple(adj.values())
        tuples[u] = {}
        for a in product(range(q), repeat=len(adj)):
            z = host.vertex()
            tuples[u][a] = z
            for edge, j in zip(ports[u], a):
                cells[edge, j].append(z)
    roots = {}
    for i in POINTS:
        roots[i] = host.vertex()
        cells[i] = [roots[i], *tuples[i*L].values()]
    trees = {key: host.tree(leaves) for key, leaves in cells.items()}
    n, m = len(host.adj), len(host.edges)
    t = 2*len(F)*q**3 + (8*L-2*len(F))*q**2
    r = q*(8*L+len(F)) + 8
    w = 6*len(F)*q**3 + 2*(8*L-2*len(F))*q**2 + 8*(q**2+1)
    assert (n, m) == (t+8+w-2*r, 2*w-3*r)
    # Full order is odd and just below a power of two.
    v = (1 << (5*n-2*m+32).bit_length()) - 1
    a, b = padding(v - (5*n-2*m))
    for _ in range(a):
        host.vertex()
    for _ in range(b):
        host.join(host.vertex(), host.vertex())
    wants = [u for u, adj in enumerate(host.adj) for _ in range(4-len(adj))]
    # A cycle plus antipodal chords suffices to test completion and charge
    # transport. Its expansion as a growing family is not assumed.
    core = [host.vertex() for _ in wants]
    h = len(core)//2
    assert 2*h == len(core) and h >= 3
    host.cycle(core)
    for i in range(h):
        host.join(core[i], core[i+h])
    for i, j in zip(core, wants):
        host.join(i, j)
    assert len(host.adj) == v and len(host.edges) == 2*v
    assert all(len(row) == 4 for row in host.adj)
    print("guest", n, m, "host", v, 2*v, "ports", 16*v, "charge", core[0])
    return host, source, roots, tuples, ports, trees, core[0]


def check_block(q, graphs, s, plan, occupied, row):
    host, source, roots, tuples, ports, trees, charge = graphs
    # Exhaust all smaller shores of each induced skeleton block.
    for size in range(1, len(s)//2 + 1):
        for a in combinations(s, size):
            assert sum((i in a) != (j in a)
                       for i, j in F if i in s and j in s) >= size

    u0 = min(s)*L
    anchor = roots[min(s)]
    sockets = {u for i in s for u in range(i*L, (i+1)*L)}
    kept = [e for e, (u, v) in enumerate(source.edges)
            if u in sockets and v in sockets]
    keys = list(s) + list(product(kept, range(q)))
    inside = {roots[i] for i in s} | {z for u in sockets for z in tuples[u].values()}
    physical = set()
    for key in keys:
        internal, paths = trees[key]
        assert inside.isdisjoint(internal)
        inside |= internal
        span = set().union(*paths.values())
        assert physical.isdisjoint(span)
        physical |= span
    assert charge not in inside and occupied.isdisjoint(inside)
    occupied.update(inside)
    assert physical == {f for i in inside for j, f in host.adj[i].items()
                        if j in inside}
    assert set(host.reach(anchor, inside)) == inside

    # Include noncanonical choices at sockets with an omitted link.
    spare = count = 0
    for u in sockets:
        for h, e in enumerate(ports[u]):
            if e not in kept:
                spare += sum(t[h] != 0 for t in tuples[u])
    for e in kept:
        u, v = source.edges[e]
        for j in range(q):
            paths = trees[e, j][1]
            left = [z for t, z in tuples[u].items() if t[ports[u].index(e)] == j]
            right = [z for t, z in tuples[v].items() if t[ports[v].index(e)] == j]
            assert set(paths) == set(left + right)
            for x, y in product(left, right):
                assert host.boundary(paths[x] ^ paths[y]) == {x, y}
                count += 1
    for i in s:
        paths = trees[i][1]
        for z in tuples[i*L].values():
            assert host.boundary(paths[roots[i]] ^ paths[z]) == {roots[i], z}
            count += 1

    # Assemble a simultaneous row on all blocks. The formal polynomials
    # use bit 0 as the constant coefficient, one bit per table entry after it.
    addr = {e: (e + e//2 + plan + min(s)) % q for e in kept}
    chosen = {u: tuples[u][tuple(addr.get(e, 0) for e in ports[u])] for u in sockets}
    slope = {}
    want = [0] * len(host.adj)
    for key in keys:
        ends = None
        if key in s:
            bit = 1
            if key == min(s):
                ends = anchor, chosen[u0]
                want[chosen[u0]] ^= 1
        else:
            e, j = key
            bit = 1 << (1+q*e+j)
            if addr[e] == j:
                x, y = ends = tuple(chosen[u] for u in source.edges[e])
                want[x] ^= bit
                want[y] ^= bit
        paths = trees[key][1]
        for f in set().union(*paths.values()):
            assert f not in slope
            slope[f] = bit
        if ends:
            x, y = ends
            walk = paths[x] ^ paths[y]
            assert walk.isdisjoint(row)
            row.update(walk)
    assert set(slope) == physical
    return inside, anchor, slope, want, count, spare


def check(q):
    graphs = build(q)
    host, _, roots, _, _, _, charge = graphs
    all_v = set(range(len(host.adj)))
    bfs = host.reach(charge, all_v)
    assert set(bfs) == all_v
    # The same public charge works for all choices of anchor and budget.
    masks = {}
    for root in roots.values():
        w, walk = root, set()
        while w != charge:
            w, f = bfs[w]
            walk.add(f)
        assert host.boundary(walk) == {root, charge}
        masks[root] = walk
    pieces = {}
    blocks = paths = missing = exteriors = 0
    for plan in POINTS:
        occupied, row = set(), set()
        parts = [check_block(q, graphs, s, plan, occupied, row) for s in anchors(plan)]
        pieces[plan] = [a[0] for a in parts]
        for inside, root, slope, want, count, spare in parts:
            got = [0] * len(host.adj)
            got[charge] = 1
            for f in row:
                x, y = host.edges[f]
                bit = slope.get(f, 0)
                got[x] ^= bit
                got[y] ^= bit
            assert {w for w in all_v if got[w] != want[w]} == {charge, root}
            for f in masks[root]:
                x, y = host.edges[f]
                got[x] ^= 1
                got[y] ^= 1
            assert got == want
            # Check every full host port at every exterior vertex.
            for w in all_v - inside:
                star = list(host.adj[w].values())
                for addr in product((0, 1), repeat=4):
                    val = int(w == charge)
                    for a, f in zip(addr, star):
                        val ^= int(f in masks[root]) ^ (a * slope.get(f, 0))
                    assert val == 0
                    exteriors += 1
            blocks += 1
            paths += count
            missing += spare
    a, b = pieces[4][0], pieces[3][0]
    assert a & b and a - b and b - a
    union = set().union(*(u for sets in pieces.values() for u in sets))
    assert union == pieces[0][0] and blocks == 27 and missing > 0
    print("blocks", blocks, "endpoint pairs", paths, "spare tuples", missing,
          "exterior ports", exteriors)
    print("distinct guest vertices", len(union), "crossing", len(a & b), len(a-b), len(b-a))


def boundary_orders():
    # Constants from the prior graph check. No graphs allocated at this size.
    c = 1 << 28
    d = 2*(c+1)
    length = 58*(c+1)
    a = (4*length+2) << (3*32784)
    active = small = equality = 0
    residues = set()
    for p in (64, 83, 128, 151):
        # On each side of powers of two in skeleton order, host order
        # and the transition n = d * 2^k * ceil(log_2 n).
        at = ((1 << p)//(d*p)).bit_length()-1
        for target in ((1 << p)*10*a, 1 << (a.bit_length()+p),
                       (d << at)*p*10*a):
            for offset in range(-5, 6):
                v = target + offset
                n = v//(10*a)
                assert 10*a*n <= v <= 20*a*n
                for initial in (5*a*n, 5*a*n-1):
                    delta = v - initial
                    residues.add(delta % 5)
                    padding(delta)
                threshold = (n-1).bit_length()
                k0 = (n//(d*threshold)).bit_length()-1
                for k in (0, k0-1, k0, k0+1, k0+2, n.bit_length(), v.bit_length()):
                    pieces = 1 << k
                    t = n//(d*pieces)
                    if t < threshold:
                        small += 1
                        assert k > k0 and v < 20*a*d*pieces*threshold
                    else:
                        active += 1
                        equality += (t == threshold)
                        assert k <= k0 and pieces*t*d <= n
                        assert v <= 40*a*d*pieces*t
    assert len(residues) == 5 and active and small and equality
    print("scales", active, "at threshold", equality, "tail", small)


if __name__ == "__main__":
    check(2)
    check(3)
    boundary_orders()
