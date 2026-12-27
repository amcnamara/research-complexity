"""One physical host per run. Bit 0 of each affine form is its constant.
Other bits are independent entries of a fixed source table. Standard library.
"""
from itertools import combinations, product
from random import Random

BASE = ((0, 1), (1, 2), (2, 3), (0, 3), (0, 2))
POINTS = frozenset(range(4))


def split(lengths, edges, cubic=False):
    """Cycles, with consecutive sockets for links and optional local chords."""
    rings = []
    out = []
    start = 0
    for length in lengths:
        row = list(range(start, start + length))
        start += length
        rings.append(row)
        out.extend(zip(row, row[1:] + row[:1]))
    used = [0] * len(rings)
    for i, j in edges:
        out.append((rings[i][used[i]], rings[j][used[j]]))
        used[i] += 1
        used[j] += 1
    for i, ring in enumerate(rings):
        rest = ring[used[i]:]
        if cubic:
            mid = len(rest) // 2
            assert len(rest) >= 4 and len(rest) == mid * 2
            out.extend(zip(rest[:mid], rest[mid:]))
        else:
            assert rest
    return rings, out


def core(order):
    # Small-cycle test input only. No asymptotic expansion claim.
    j = 8
    l = order // (j + 1)
    assert l >= 5
    links = [(i, (i + 1) % l) for i in range(l)] + [(0, 2)]
    lengths = [j + int(i in (0, 2)) for i in range(l)]
    extra = order - sum(lengths)
    assert extra % 2 == 0 and 0 <= extra <= 2 * l
    for i in range(extra // 2):
        lengths[i] += 2
    assert sum(lengths) == order
    return split(lengths, links, cubic=True)[1]


def padding(diff):
    b = next(b for b in range(5) if (diff - 8 * b) % 5 == 0)
    assert diff >= 8 * b
    return (diff - 8 * b) // 5, b


def forest(adj, starts, allowed):
    """Attach every other vertex to the first known one along a BFS path."""
    order = sorted(starts)
    seen = set(starts)
    parents = []
    for v in order:
        for w, f in adj[v]:
            if w in allowed and w not in seen:
                seen.add(w)
                parents.append((w, v, f))
                order.append(w)
    assert seen == allowed
    return parents


def solve(parents, defects, table0):
    for w, v, f in reversed(parents):
        table0[f] = defects[w]
        defects[v] ^= defects[w]
        defects[w] = 0


class Host:
    def vertex(self):
        self.adj.append([])
        return len(self.adj) - 1

    def edge(self, a, b):
        assert a != b and all(v != b for v, _ in self.adj[a])
        f = len(self.edges)
        self.adj[a].append((b, f))
        self.adj[b].append((a, f))
        self.edges.append((a, b))
        return f

    def tree(self, key, leaves):
        # Trivalent caterpillar, with private interiors.
        path = [self.vertex() for _ in range(len(leaves) - 2)]
        assert len(path) >= 2
        self.interior[key] = set(path)
        begin = len(self.edges)
        for a, b in zip(path, path[1:]):
            self.edge(a, b)
        for i, z in enumerate(leaves):
            self.edge(z, path[min(max(i - 1, 0), len(path) - 1)])
        self.tree_edges[key] = set(range(begin, len(self.edges)))
        # Store actual paths through physical edges, independent of cell values.
        self.routes[key] = {}
        for a, b in combinations(leaves, 2):
            f, g = begin + len(path) - 1 + leaves.index(a), begin + len(path) - 1 + leaves.index(b)
            lo, hi = self.edges[f][1] - path[0], self.edges[g][1] - path[0]
            route = (f, g, *range(begin + lo, begin + hi))
            self.routes[key][a, b] = self.routes[key][b, a] = route

    def __init__(self, q, length):
        self.q, self.length = q, length
        self.rings, self.src = split([length] * 4, BASE)
        self.adj, self.edges = [], []
        self.tuples, self.inc = {}, {}
        self.tree_edges, self.interior, self.routes = {}, {}, {}
        for u in range(4 * length):
            es = [e for e, ends in enumerate(self.src) if u in ends]
            self.inc[u] = es
            self.tuples[u] = {t: self.vertex() for t in product(range(q), repeat=len(es))}
        self.anchors = [self.vertex() for _ in POINTS]
        for e, ends in enumerate(self.src):
            for j in range(q):
                leaves = [z for u in ends for t, z in self.tuples[u].items()
                          if t[self.inc[u].index(e)] == j]
                self.tree((e, j), leaves)
        for i in POINTS:
            self.tree(i, [self.anchors[i], *self.tuples[self.rings[i][-1]].values()])
        m, ln = len(BASE), 4 * length
        t = 2*m*q**3 + (ln-2*m)*q**2
        r = q*(ln+m) + 4
        w = 6*m*q**3 + 2*(ln-2*m)*q**2 + 4*(q**2+1)
        n, e = len(self.adj), len(self.edges)
        assert (n, e) == (t+4+w-2*r, 2*w-3*r)
        assert max(map(len, self.adj)) == 3
        self.guest = n, e
        # Request an exact order with unused vertices and independent edges.
        target = 5*n - 2*e + 37
        a, b = padding(37)
        for _ in range(a):
            self.vertex()
        for _ in range(b):
            self.edge(self.vertex(), self.vertex())
        requests = [x for x, row in enumerate(self.adj) for _ in range(4-len(row))]
        self.charge = len(self.adj)  # first core vertex, before any choice of S
        ids = [self.vertex() for _ in requests]
        for u, v in core(len(ids)):
            self.edge(ids[u], ids[v])
        for u, v in zip(requests, ids):
            self.edge(u, v)
        assert all(len(row) == 4 for row in self.adj)
        assert len(self.adj) == target and len(self.edges) == 2*target
        self.vertices = set(range(target))
        forest(self.adj, {self.charge}, self.vertices)

    def piece(self, S):
        sockets = {u for i in S for u in self.rings[i]}
        es = [e for e, (u, v) in enumerate(self.src) if u in sockets and v in sockets]
        keys = set(S) | set(product(es, range(self.q)))
        U = {z for u in sockets for z in self.tuples[u].values()}
        U.update(self.anchors[i] for i in S)
        U.update(x for key in keys for x in self.interior[key])
        internal = {f for f, (u, v) in enumerate(self.edges) if u in U and v in U}
        assert internal == {f for key in keys for f in self.tree_edges[key]}
        assert self.charge not in U
        return sockets, es, keys, U, internal

    def test_piece(self, S, rng, root):
        q = self.q
        sockets, es, keys, U, internal = self.piece(S)
        anchor = self.anchors[root]
        reserve = self.rings[root][-1]
        assert root in S
        tree = forest(self.adj, {anchor}, U)
        outside = forest(self.adj, U, self.vertices)
        assert len(tree) == len(U) - 1
        defects = [int(w == self.charge) for w in range(len(self.adj))]
        zero = [0] * len(self.edges)
        solve(outside, defects, zero)
        assert sum(defects) % 2 == 1 and all(not defects[w] for w in self.vertices-U)
        # No mask leaves these extra defects even on the all-zero column.
        defects[anchor] ^= 1
        unmasked = any(defects)
        solve(tree, defects, zero)
        assert not any(defects)
        one = zero.copy()
        for key in keys:
            data = 1 if key == root or isinstance(key, int) else 1 << (1+q*key[0]+key[1])
            for f in self.tree_edges[key]:
                one[f] ^= data
        base = [int(v == self.charge) for v in range(len(self.adj))]
        for f, (u, v) in enumerate(self.edges):
            if f not in internal:
                assert one[f] == zero[f]
            base[u] ^= zero[f]
            base[v] ^= zero[f]
        assert sum(base) == base[anchor] == 1
        # The comparison at every exterior port is satisfied, for ANY address.
        # Test all assignments on the two smallest orders at L=4.
        exhaustive = len(S) <= 2 and self.length == 4
        if exhaustive:
            rows = product(range(q), repeat=len(es))
        else:
            rows = [(j,)*len(es) for j in range(q)]
            rows += [tuple(j*int(i == h) for i in es) for j in range(1, q) for h in es]
            rows += [tuple(rng.randrange(q) for _ in es) for _ in range(64)]
        count = 0
        for word in rows:
            x = dict(zip(es, word))
            chosen = {u: self.tuples[u][tuple(x.get(e, 0) for e in self.inc[u])] for u in sockets}
            used = set(self.routes[root][anchor, chosen[reserve]])
            want = {chosen[reserve]: 1}
            for e in es:
                u, v = self.src[e]
                a, b = chosen[u], chosen[v]
                label = (e, x[e])
                used.update(self.routes[label][a, b])
                z = 1 << (1+q*e+x[e])
                want[a] = want.get(a, 0) ^ z
                want[b] = want.get(b, 0) ^ z
            assert used <= internal
            got = {anchor: 1}
            for f in used:
                u, v = self.edges[f]
                for w in (u, v):
                    got[w] = got.get(w, 0) ^ one[f] ^ zero[f]
            # Exact affine forms cover every column, including constants.
            assert {w: d for w, d in got.items() if d} == want
            count += 1
        return count, int(unmasked), exhaustive

    def test_packing(self, pieces):
        earlier = {}
        ub = None
        for S in pieces:
            _, _, _, U, internal = self.piece(S)
            assert not U.intersection(earlier)
            # Save one full tuple indicator per active vertex with all
            # crossing addresses zero. Future vertices are saturated.
            row = {u: 1 << sum(1 << i for i, (_, f) in enumerate(self.adj[u])
                                if f in internal and f % 3) for u in U}
            if ub is not None:
                # Negatives are unrestricted on active vertices but clamped
                # on earlier vertices. Compare even their coordinatewise maximum.
                assert all((earlier.get(u, 65535) & ~ub[u]) == 0 for u in self.vertices)
            earlier.update(row)
            ub = [earlier.get(u, 65535) for u in range(len(self.adj))]
        return len(earlier)

    def test_cuts(self):
        count = 0
        for size in range(1, 5):
            for SS in combinations(POINTS, size):
                S = set(SS)
                if size == 2 and SS not in BASE:
                    continue
                # First verify the skeleton premise h=1.
                for a in range(1, size//2 + 1):
                    for X in combinations(S, a):
                        assert sum((i in X) != (j in X) for i, j in BASE
                                   if i in S and j in S) >= a
                sockets, es, *_ = self.piece(S)
                ix = {u: i for i, u in enumerate(sorted(sockets))}
                ends = [(1 << ix[self.src[e][0]], 1 << ix[self.src[e][1]]) for e in es]
                # One representative per nontrivial cut (last socket outside).
                for mask in range(1, 1 << (len(sockets)-1)):
                    w = min(mask.bit_count(), len(sockets)-mask.bit_count())
                    d = sum(bool(mask & a) != bool(mask & b) for a, b in ends)
                    assert w <= self.length * 3 * d
                    count += 1
        return count


def main():
    rng = Random(20261227)
    for diff in range(32, 10000):
        a, b = padding(diff)
        assert a*5 + b*8 == diff and 0 <= b < 5
    for order in range(96, 1000, 2):
        edges = core(order)
        assert len(edges) == 3*order//2 == len(set(tuple(sorted(e)) for e in edges))
        degree = [0]*order
        for u, v in edges:
            assert u != v
            degree[u] += 1
            degree[v] += 1
        assert set(degree) == {3}
    for q, length in [(2, 4), (3, 4), (2, 5)]:
        g = Host(q, length)
        print(f"q={q} L={length} guest={g.guest} v={len(g.adj)} E={len(g.edges)} P={16*len(g.adj)}")
        packed = [g.test_packing(order) for order in (
            ((0,), (1,), (2,), (3,)), ((0, 1), (2, 3)), ((0, 3), (1, 2)), (POINTS,))]
        assert packed[-1] == g.guest[0] and packed[0] < min(packed[1:3]) < packed[-1]
        totals, missed, cases = [0, 0], 0, 0
        for size in range(1, 5):
            for S in combinations(POINTS, size):
                if size == 2 and S not in BASE:
                    continue
                for root in sorted(set([min(S), max(S)])):
                    count, fails, full = g.test_piece(S, rng, root)
                    totals[0 if full else 1] += count
                    missed += fails
                    cases += 1
        assert missed and cases == 24
        print(f"  unions={packed} exhaustive={totals[0]} sampled={totals[1]} "
              f"no-mask failures={missed}/{cases}")
        if q == 2:
            print(f"  source cuts={g.test_cuts()}")


if __name__ == "__main__":
    main()
