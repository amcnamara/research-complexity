"""Integer checks of the dyadic examples, including joint forest distributions."""
from collections import Counter, defaultdict
from heapq import heappop, heappush


def lowbit(x):
    return x & -x


def check(k, complete, single=False):
    B = 1 << k
    levels = 1 if single else k
    M = B ** levels
    one = M * levels * k  # multiply all weights by this
    s = 2*M - 1

    def v(side, i):
        return side*s + 2*i

    def spoke(side, i):
        return (v(side, i), v(1-side, 0)+1)

    def gap(side, i):
        return (v(side, i)-1, v(side, i))

    def fixed(side, i):
        return (v(side, i), v(side, i)+1)

    both = range(2)
    path = [fixed(side, i) for side in both for i in range(M-1)]
    cross = [spoke(side, i) for side in both for i in range(M)]
    graph = cross + path
    beta = levels
    z = {e: beta for e in cross} | {e: one for e in path}
    h = z.copy()
    chord, half, event, drop = {}, {}, [], {}
    left = {}
    for side in both:
        c = 1
        while c < M:
            for a in range(0, M, c*B):
                seq = sorted(range(1, B), key=lowbit)
                for j in seq:
                    i = a+j*c
                    d = c*lowbit(j)
                    e = gap(side, i)
                    f = (v(side, a), v(side, i))
                    chord[e], half[e], drop[e] = f, d, c
                    left[e] = (side, i)
                    event.extend([(e, offset) for offset in range(d)])
                    z[e], h[e] = one-c, one-d
                    z[f], h[f] = one, d
                    graph.append(e)
                graph.extend(chord[gap(side, a+j*c)] for j in reversed(seq))
            c *= B
    assert len(event) == one and len(set(graph)) == len(graph) == 8*M-6
    assert sum(one-z[e] for e in chord) * B == 2*(B-1)*one//k
    assert sum(z[e] for e in cross) == 2*one//k
    # Construct the fractional degree-one witness by the path recurrence.
    p = Counter({f: h[f] for f in chord.values()})
    incident = Counter()
    for (a, b), w in p.items():
        incident[a] += w
        incident[b] += w
    for side in both:
        t = 0
        for i in range(M):
            if i:
                p[gap(side, i)] = t
            t += incident[v(side, i)]
            if i < M-1:
                p[fixed(side, i)] = one-t
        assert t == one
    degrees = Counter()
    for a, b in graph:
        w = p[a, b]
        assert 0 <= w <= h[a, b] <= z[a, b] <= one
        degrees[a] += w
        degrees[b] += w
    assert all(degrees[i] == one for i in range(2*s))

    # Directly check earlier-path exclusion potentials. Verify bypass by
    # inspecting the two groups for every gap, and the series capacities
    # for every interval from an earlier chord endpoint to the next target.
    adjacency = defaultdict(list)
    seen = set()
    chords = set(chord.values())
    for e in graph:
        a, b = e
        todo, dist = [(0, a)], {a: 0}
        while todo:
            length, u = heappop(todo)
            if length >= h[e]:
                break
            assert u != b
            if dist[u] == length:
                for w, cost in adjacency[u]:
                    if length + cost < dist.get(w, one):
                        dist[w] = length + cost
                        heappush(todo, (dist[w], w))
        if e in chord:
            side, i = left[e]
            d = half[e]
            assert all(spoke(side, j) in seen for j in range(i-d, i+d))
            assert all(gap(side, j) in seen and h[gap(side, j)] >= d
                       for j in range(i-d+1, i+d) if j != i)
            assert z[e]-h[e] <= d*beta
        elif e in chords:
            # Each path gap with index r between a and b has its own
            # incoming shortcut. A processed one gives unit supply from
            # its start. An unprocessed one must have sufficient h.
            side = b // s
            for j in range((a % s)//2+1, (b % s)//2+1):
                g = gap(side, j)
                assert g in seen
                start, end = chord[g]
                assert a <= start < end <= b
                assert chord[g] in seen or h[g] >= one-h[e]
        else:
            assert h[e] == z[e]
        seen.add(e)
        adjacency[a].append((b, one-z[e]))
        adjacency[b].append((a, one-z[e]))

    def snapshot(length):
        prefix = set(graph[:length])
        pending = {e for e in chord if e in prefix and chord[e] not in prefix}
        assigned = [[] for _ in event]
        remain = Counter({e: beta for e in cross if e in prefix})
        spare = []
        for slot, (e, offset) in enumerate(event):
            if e in pending:
                side, i = left[e]
                # Couple the two uniform choices by the same offset.
                for j in (i-half[e]+offset, i+offset):
                    w = spoke(side, j)
                    assert remain[w] > 0
                    remain[w] -= 1
                    assigned[slot].append(w)
            else:
                spare.append(slot)
        for w in remain.elements():
            assigned[spare.pop()].append(w)
        graph_count, tree_count = Counter(), Counter()
        internal = prefix - set(cross)
        trunk = internal - set(chord.values())
        for slot, (e, offset) in enumerate(event):
            g = internal | set(assigned[slot])
            t = (trunk - {e}) | set(assigned[slot])
            if offset < drop[e]:
                g.discard(e)
            if chord[e] in prefix:
                t.add(chord[e])
            assert t <= g
            graph_count.update(g)
            tree_count.update(t)
            # Acyclic, and both endpoints of each graph edge connected.
            parent = list(range(2*s))

            def root(i):
                while parent[i] != i:
                    parent[i] = parent[parent[i]]
                    i = parent[i]
                return i

            for i, j in t:
                a, b = root(i), root(j)
                assert a != b
                parent[a] = b
            assert all(root(i) == root(j) for i, j in g-t)
        assert all(graph_count[e] == z[e] and tree_count[e] == h[e] for e in prefix)

    sizes = (range(len(graph)+1) if complete else
             [len(cross)+len(path)+B-1, len(graph)-(B-1), len(graph)])
    if single:
        sizes = [len(graph)]
    for length in sizes:
        snapshot(length)
    assert sum(h[chord[gap(0, i)]] for i in (B//4, B//2)) > sum(
        one-z[gap(0, i)] for i in range(1, B//2+1))
    print(f"k={k}: {2*s} vertices, {len(graph)} ordered edges, "
          f"{len(sizes)} snapshots of {one} atoms, two-chord test fails as predicted")


if __name__ == "__main__":
    check(2, True)
    check(3, False)
    check(5, False, single=True)
    check(8, False, single=True)
