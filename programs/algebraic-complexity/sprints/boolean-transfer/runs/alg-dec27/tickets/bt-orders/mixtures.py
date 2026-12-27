"""Exact checks on deliberately scheduled star-first orders and reversals.

The physical paths have three legs. The general probability estimate for
arbitrary preassigned orders uses longer paths and is a hand argument.
All weights below have the common integer denominator 'one'.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from heapq import heappop, heappush


def edge(a, b):
    return (a, b) if a < b else (b, a)


def check_forest(n, graph, tree):
    assert tree <= graph
    parent = list(range(n))

    def root(u):
        while u != parent[u]:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    for a, b in tree:
        i, j = root(a), root(b)
        assert i != j
        parent[i] = j
    assert all(root(i) == root(j) for i, j in graph - tree)


def passive(n, root, order, z, one, reference, law):
    """Use the final graph law of the active branch in either order."""
    counts = Counter()
    for changes, weight in law.items():
        graph = reference ^ changes
        counts.update({e: weight for e in graph})
        label = list(range(n))
        def find(i):
            while i != label[i]:
                label[i] = label[label[i]]
                i = label[i]
            return i

        adj = [set() for _ in label]
        tree = set()
        for a, b in order:
            if (a, b) in graph and find(a) != find(b):
                tree.add((a, b))
                adj[a].add(b)
                adj[b].add(a)
                label[find(b)] = find(a)
        check_forest(n, graph, tree)
        todo = [i for i in range(n) if len(adj[i]) == 1]
        need = [v != root for v in range(n)]
        select = set()
        while todo:
            v = todo.pop()
            if adj[v]:
                u = adj[v].pop()
                adj[u].remove(v)
                if need[v]:
                    select.add(edge(u, v))
                    need[v] = False
                    need[u] = not need[u]
                if len(adj[u]) == 1:
                    todo.append(u)
        assert not any(need)
        assert not any(root in e for e in select)
    assert sum(law.values()) == one and all(counts[e] == z[e] for e in order)


def trial(k, depth, reverse):
    B = 2 ** k
    M = B ** depth
    m = 4*M - 3
    one = M*depth*k
    # Physical labels 0 .. 2m-1 are internal path vertices. All logical
    # endpoints and all pendants come later in the vertex order.
    v = [2*m + 2*i for i in range(M)]
    u = [a+1 for a in v[:-1]]
    w = v[-1] + 1
    link, root = w+2*k, w+2*k+1
    n = root + 1 + 2*m
    spokes = [edge(a, w) for a in v]
    fixed = [edge(a, b) for a, b in zip(v, u)]
    gaps = [None] + [edge(a, b) for a, b in zip(u, v[1:])]
    chords, mass, remove, starts = {}, {}, {}, {}
    logical = spokes + fixed
    c = 1
    while c < M:
        # Interleave blocks of equal size within rounds.
        levels = defaultdict(list)
        for j in range(1, B):
            for a in range(0, M, B*c):
                i = a + j*c
                chords[i] = edge(v[a], v[i])
                mass[i] = c*(j & -j)
                remove[i] = c
                starts[i] = a
                levels[j & -j].append(i)
        for l in sorted(levels):
            logical.extend(gaps[i] for i in levels[l])
        for l in sorted(levels, reverse=True):
            logical.extend(chords[i] for i in reversed(levels[l]))
        c *= B
    assert len(logical) == len(set(logical)) == m
    assert 2*sum(mass.values()) == one
    Z = {e: one for e in logical}
    Z.update({e: depth for e in spokes})
    H = Z.copy()
    P, incident = Counter(), Counter()
    for i in range(1, M):
        Z[gaps[i]] -= remove[i]
        H[gaps[i]] -= mass[i]
        P[chords[i]] = H[chords[i]] = mass[i]
        incident[starts[i]] += mass[i]
        incident[i] += mass[i]
    prefix = 0
    for i in range(M):
        if i:
            P[gaps[i]] = prefix
        prefix += incident[i]
        if i+1 < M:
            P[fixed[i]] = one - prefix
    assert prefix == one

    paths, carrier, full = {}, {}, set()
    y, z, h, p = {}, {}, {}, {}
    for j, e in enumerate(logical):
        a = 2*(m-1-j if reverse else j)
        b = a+1
        paths[e] = [edge(e[0], a), edge(a, b), edge(b, e[1])]
        carrier[e] = paths[e][2 if e in spokes else j % 3]
        full.update([edge(a, root+1+a), edge(b, root+1+b)])
    full.update(edge(i, i+1) for i in range(w, link-1))
    full.update([edge(root, link), edge(link, v[0])])
    for e in full:
        y[e] = z[e] = h[e] = p[e] = one
    p[edge(link, v[0])] = 0
    for i in range(w+1, link-1, 2):
        p[edge(i, i+1)] = 0
    order = sorted(list(full)+[f for path in paths.values() for f in path], reverse=reverse)
    time = {e: i for i, e in enumerate(order)}
    last = {e: max(paths[e], key=time.get) for e in logical}
    assert sorted(logical, key=lambda e: time[last[e]]) == logical
    for e in logical:
        for f in paths[e]:
            z[f] = Z[e] if f == carrier[e] else one
            y[f] = 0 if e in spokes and f == carrier[e] else one
            h[f] = z[f] - (Z[e]-H[e] if f == last[e] else 0)
            p[f] = P[e]
            assert 0 <= p[f] <= h[f] <= z[f] <= one
            assert h[f] >= H[e]
            if f != last[e]:
                assert h[f] >= Z[e]-H[e]
    # Active stars are singleton mixtures at logical vertices and the
    # center. At a subdivision vertex the two path marginals coincide.
    degrees = Counter()
    for f in order:
        for x in f:
            degrees[x] += p[f]
    assert all(degrees[i] == one for i in range(2*m, n))
    for e in logical:
        assert len({p[f] for f in paths[e]}) == 1

    # Verify the earlier length condition on the actual three-leg edges.
    adjacency = defaultdict(list)
    for e in order:
        a, b = e
        todo, dist = [(0, a)], {a: 0}
        while todo:
            cost, node = heappop(todo)
            if cost >= h[e]:
                break
            assert node != b
            if cost == dist[node]:
                for to, length in adjacency[node]:
                    if cost+length < dist.get(to, one):
                        dist[to] = cost+length
                        heappush(todo, (dist[to], to))
        adjacency[a].append((b, one-z[e]))
        adjacency[b].append((a, one-z[e]))

    # Capacity checks for the earlier routes. A gap splits across its
    # two adjacent groups. A chord uses gap flow and older shortcuts.
    end = {e: time[last[e]] for e in logical}
    for i in range(1, M):
        d, e = mass[i], gaps[i]
        assert all(end[spokes[j]] < end[e] and H[spokes[j]] >= 1
                   for j in range(i-d, i+d))
        assert all(end[gaps[j]] < end[e] and H[gaps[j]] >= d
                   for j in range(i-d+1, i+d) if j != i)
        assert all(end[fixed[j]] < end[e] for j in range(i-d, i+d-1))
        assert Z[e]-H[e] <= d
        target = chords[i]
        demand = Counter({i: one-H[target]})
        for j in range(i, starts[i], -1):
            through = min(demand[j], H[gaps[j]])
            assert end[gaps[j]] < end[target] and end[fixed[j-1]] < end[target]
            demand[j-1] += through
            extra = demand[j]-through
            if extra:
                assert starts[j] >= starts[i] and end[chords[j]] < end[target]
                assert extra <= H[chords[j]]
                demand[starts[j]] += extra
        assert demand[starts[i]] == one-H[target]

    # Check the full physical prefix law on the small two-level test.
    # One independent uniform choice per group may be coupled by offset.
    chord_set = set(chords.values())
    spoke_set = set(spokes)
    events = [(i, j) for i in range(1, M) for j in range(mass[i])]
    events += [(0, 0)]*(one-len(events))
    lengths = range(len(order)+1) if depth == k else [len(order)]
    reference = {f for f in order if y[f]}
    final_law = Counter()
    for length in lengths:
        available = set(order[:length])
        pending = {i for i in mass if end[gaps[i]] < length <= end[chords[i]]}
        remaining = Counter({e: depth for e in spokes if end[e] < length})
        payments = [[] for _ in events]
        free = []
        for slot, (i, j) in enumerate(events):
            if i in pending:
                for index in (i-mass[i]+j, i+j):
                    f = spokes[index]
                    assert remaining[f] > 0
                    remaining[f] -= 1
                    payments[slot].append(f)
            else:
                free.append(slot)
        for f in remaining.elements():
            payments[free.pop()].append(f)
        gc, tc = Counter(), Counter()
        for slot, (i, j) in enumerate(events):
            graph = set(available)
            tree = set(available)
            for e in logical:
                if end[e] >= length:
                    if slot >= Z[e]:
                        graph.discard(carrier[e])
                        tree.discard(carrier[e])
                    continue
                present = e not in spoke_set or e in payments[slot]
                if i and e == gaps[i] and j < remove[i]:
                    present = False
                if not present:
                    graph.remove(carrier[e])
                    tree.remove(carrier[e])
                elif (e in chord_set and e != chords.get(i)) or (i and e == gaps[i]):
                    tree.remove(last[e])
            check_forest(n, graph, tree)
            if length == len(order):
                changes = frozenset(graph ^ reference)
                assert len(changes) <= 1
                final_law[changes] += 1
            gc.update(graph)
            tc.update(tree)
        assert all(gc[f] == z[f] and tc[f] == h[f] for f in available)

    # Passive graphs have the opposite order on half the branches.
    for passive_order in (order, order[::-1]):
        passive(n, root, passive_order, y, one, reference, {frozenset(): one})
        passive(n, root, passive_order, z, one, reference, final_law)
    print(f"k={k}, depth={depth}, reverse={reverse}: {len(order)} support edges, "
          f"{len(lengths)} prefixes of {one} atoms, {len(final_law)} final graphs passed")
    return y, z, one, n-1


def compare(k, depth):
    # T=4 per side. Copy each private labeling twice. Blocks may be
    # juxtaposed in the global vertex order: all extra edges have zero
    # input, and attachments to the central vertex are bridges.
    data = [trial(k, depth, reverse) for reverse in (False, True)]
    raw = [data[int(i >= 2)] for i in range(4)]
    results = []
    for reverse in (False, True):
        selected = [2, 3] if reverse else [0, 1]
        mean = Counter()
        for phase, on in enumerate(selected):
            central = []
            for i, (y, active, one, _) in enumerate(raw):
                if i == on:
                    central.append(i)
                    value = active
                    assert (i >= 2) == reverse
                elif i in selected:
                    value = y
                else:
                    # In the other two branches use passive samples,
                    # with opposite assignments of active-input phase.
                    value = active if (i % 2 == phase) else y
                mean.update({(i,f): Fraction(num, 2*one) for f,num in value.items()})
            assert len(central) == 1
        results.append(mean)
    assert results[0] == results[1]
    loss = 2*sum(abs(results[0][i,f]-Fraction(y[f],one))
                 for i,(y,_,one,_) in enumerate(raw) for f in y)
    assert loss == Fraction(8*(2**k)-4, 2**k*k)
    print(f"two sides: {2+2*sum(d[3] for d in raw)} vertices, "
          f"common input on opposite orders, ordinary loss {loss}")


if __name__ == "__main__":
    for k, depth in ((2, 2), (4, 1), (8, 1)):
        compare(k, depth)
