"""Check hidden data positions as edges of labelled graphs, independent of the rails."""
from itertools import combinations, product
from math import comb, isqrt
from random import Random


def clique(adj, pool, need):
    if not need:
        return True
    while pool.bit_count() >= need:
        bit = pool & -pool
        pool ^= bit
        if clique(adj, pool & adj[bit.bit_length() - 1], need - 1):
            return True
    return False


def layout(kind, style):
    # Build the actual graph before the joined singleton parts. Records are
    # labels here, but the clique test uses only adjacency, never the labels.
    if kind == 'hc':
        old = list(combinations(range(3), 2))
        records = [list(range(3)) for _ in range(2)]
        waive = [list(e) for e in old]
        compatible = lambda x, y: x != y
        forbid = lambda x, y: x == y
        target = lambda x: bool(x)
    else:
        old = list(product(range(2), repeat=2))
        records = [[e for e in old if e[0] == i] for i in range(2)]
        waive = [[e] for e in old]
        compatible = lambda x, y: x[1] != y[1]
        forbid = lambda x, y: x == y
        target = lambda x: x & 9 == 9 or x & 6 == 6
    r = len(old)
    b = 4 if style == 'full' else 3
    parts = []
    for row in records:
        parts.append([('cert', x) for x in row])
    for i in range(r):
        parts.append([('left', i)] * (b if style == 'star' else 2)
                     + [('waiver', e) for e in waive[i]])
    rights = [None] if style == 'star' else range(r)
    for i in rights:
        parts.append([('right', i)] * (1 if style == 'star' else 2))
    v = [(i, tag, x) for i, row in enumerate(parts) for tag, x in row]
    n, p = len(v), len(parts)
    slots = [[] for _ in old]
    fixed = []
    for j, (a, f, x) in enumerate(v):
        for k, (c, g, y) in enumerate(v[:j]):
            if a == c:
                continue
            if f == g == 'cert' and not compatible(x, y):
                continue
            if f == 'waiver' and g == 'cert' and forbid(x, y):
                continue
            if f == 'right' and g == 'left' and x in (None, y):
                if len(slots[y]) < b:
                    slots[y].append((j, k))
                continue
            fixed.append((j, k))
    assert all(len(row) == b for row in slots)
    assert len(set(sum(slots, []))) == b * r
    vbig = 192 + int(style == 'star')
    threshold = (vbig + 1) // 2
    joined = threshold - p
    nonspare = n + joined
    spares = vbig - nonspare
    w = comb(vbig, 2) // 2
    a = 1 if kind == 'hc' else 2
    low = w - a - (len(fixed) + joined*n + comb(joined, 2))
    capacity = spares * (threshold - 2)
    assert 0 <= low and low + r <= capacity
    # Check the small graph at *all* position settings, also illegal ones
    # with several high positions for one label.
    def adj_of(z):
        adj = [0] * n
        for j, k in fixed + [e for i, e in enumerate(sum(slots, [])) if z >> i & 1]:
            adj[j] |= 1 << k
            adj[k] |= 1 << j
        return adj

    count = 0
    for z in range(1 << (b * r)):
        x = sum((1 << i) for i in range(r) if (z >> (i*b)) % (1 << b))
        assert clique(adj_of(z), (1 << n) - 1, p) == target(x)
        count += 1
    # Expand the actual joined graph, and test every old input at both
    # extremes of spare filling, using a fixed asymmetric placement.
    for x, extra in product(range(1 << r), [0, capacity - low]):
        z = sum(1 << (i*b + i % b) for i in range(r) if x >> i & 1)
        adj = adj_of(z) + [0] * (vbig - n)
        for j in range(n, nonspare):
            for k in range(j):
                adj[j] |= 1 << k
                adj[k] |= 1 << j
        representatives = [next(j for j, d in enumerate(v) if d[0] == i) for i in range(p)]
        representatives += list(range(n, nonspare - 2))
        for m in range(low + extra):
            j = nonspare + m // (threshold - 2)
            k = representatives[m % (threshold - 2)]
            adj[j] |= 1 << k
            adj[k] |= 1 << j
        assert sum(x.bit_count() for x in adj) == 2 * (w - a + x.bit_count() + extra)
        # A vertex of degree < threshold-1 can be removed. The surviving
        # subgraph is a join with all added singleton vertices.
        assert all(z.bit_count() < threshold - 1 for z in adj[nonspare:])
        assert all(z & ((1 << nonspare) - 1) == ((1 << nonspare) - 1) ^ (1 << j)
                   for j, z in enumerate(adj[n:nonspare], n))
        assert clique(adj, (1 << n) - 1, threshold - joined) == target(x)
    return count, 2 << r


def pack(v, r, edges):
    """Use smaller constants than (8) so the finite tests exercise both cases."""
    g = 16*r
    m = len(edges)
    deg = [0]*v
    for i, j in edges:
        deg[i] += 1
        deg[j] += 1
    order = sorted(range(v), key=lambda i: -deg[i])
    center = order[0]
    need = max(1, m // (4*g*g))
    if deg[center] * 16*r >= m:
        leaves = sorted(j if i == center else i for i, j in edges if center in (i, j))
        assert len(leaves) >= r * need
        return 1
    groups = [order[i::g] for i in range(g)]
    assert all(len(a) <= (v+g-1)//g and sum(deg[i] for i in a)*g <= deg[center]*g+2*m
               for a in groups)
    group = {x: i for i, a in enumerate(groups) for x in a}
    pairs = {}
    for i, j in edges:
        pairs.setdefault(tuple(sorted((group[i], group[j]))), []).append((i, j))
    used = set()
    for _ in range(r):
        assert 2*sum(map(len, pairs.values())) > m
        tag = max(pairs, key=lambda ab: len(pairs[ab]))
        es = pairs[tag]
        assert 2*g*g*len(es) >= m
        if tag[0] == tag[1]:
            # Greedily place each vertex opposite at least half of its
            # earlier neighbors, realizing a cut of at least half the edges.
            colors = {}
            for i in groups[tag[0]]:
                neighbors = [colors[j] for j in colors if (min(i, j), max(i, j)) in edges]
                colors[i] = int(2 * sum(neighbors) < len(neighbors))
            es = [(i, j) for i, j in es if colors[i] != colors[j]]
        assert len(es) >= need
        sites = {i for pair in es for i in pair}
        assert sites.isdisjoint(used)
        used.update(sites)
        pairs = {ab: z for ab, z in pairs.items() if set(ab).isdisjoint(tag)}
    return 0


if __name__ == "__main__":
    counts = [layout(i, j) for i in ('hc', 'matching') for j in ('star', 'full', 'partial')]
    print('core graphs, expanded graphs', *map(sum, zip(*counts)))
    rng = Random(917)
    packed = [0, 0]
    for r in (2, 4, 7):
        v = 80*r
        for p in (0.09, 0.24, 0.7):
            e = {(i, j) for i, j in combinations(range(v), 2) if rng.random() < p}
            packed[pack(v, r, e)] += 1
        packed[pack(v, r, {(0, i) for i in range(1, v)})] += 1
        # Regular union of cliques arranged to force internal groups.
        g = 16*r
        packed[pack(v, r, {(i, j) for i, j in combinations(range(v), 2) if (j-i) % g == 0})] += 1
    print('round-robin and star tests', *packed)
    for V in range(256, 20001):
        N = comb(V, 2)
        K = (V + 1)//2
        cap = V//64
        assert 3 * comb(K+cap, 2) <= N
        assert 192 * (comb(K-cap, 2) + (V-K-cap)*(K-2)) >= 131*N
        for r in range(1, V//512+1):
            assert (V//(256*r))**2 * 2**17 * r*r >= N
    print('capacity orders', 20000 - 255)
    # Ordered edge-pair split and singleton margins in (19).
    for v in range(2048, 20200):
        d = v // 4
        a = v - d
        assert 2*a*(a-1) >= v*(v-1)
        assert 5*d >= v-2 and 3*(a-2) >= 2*(v-3)
        assert 3*((v+1)//2 - v//64 - 2) >= v
        assert 4*(v//64 + (v+1)//2) <= 3*v
    print('split and singleton orders', 20200 - 2048)
    # Check both coincident and disjoint endpoints by direct enumeration.
    for v in [12, 16, 20]:
        sample = list(combinations(range(v), v//4))
        for edge in [(1, 2), (2, 3)]:
            hit = sum(not set(s).intersection([0, 1]) and
                      len(set(s).intersection(edge)) == 1 for s in sample)
            assert 16*hit >= len(sample)
    # Parameter extremes in (20)-(21), using exact integer square roots.
    for power in range(40, 150):
        m = 2**power
        for g in [m//1024, m//2048, m//1024 - 1]:
            u = isqrt(g-1)//4096 + 1
            assert (4096*(u-1))**2 < g <= (4096*u)**2
            assert 2**28*(3*u)**2 <= 576*g <= m
            assert 2*(u+g) <= m//256
    print('overlapping/disjoint edge splits, gap roundings', 6, 330)
