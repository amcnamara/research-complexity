"""Prescribed alternating cycles and Hall cuts. No matching search.

Variable-length version of the two lanes at e943af2ca6c07ad03144c3f62a8c663ca797d3dc.
Each label can have its own multiplicity. Separate four-cycles allow
context-dependent use of an additional occurrence in another component.
"""
from collections import defaultdict, deque
from itertools import combinations, product


def graph(lengths):
    # Arc (u,v) means edge from 2*u (left) to 2*v+1 (right).
    labels, lanes, cuts = {}, [], []
    size = 1
    tails = [0]
    for i, length in enumerate(lengths):
        cut = {0} | set(range(2, 2*size))
        stage = []
        for bit in range(2):
            row = list(range(size, size+length+1))
            size += len(row)
            cut.update([2*row[0], 2*row[0]+1])
            for a in tails:
                labels[a, row[0]] = None
            for a, b in zip(row, row[1:]):
                labels[a, b] = (i, bit)
            stage.append(row)
        tails = [row[-1] for row in stage]
        cuts.append(cut)
        lanes.append(stage)
    for a in tails:
        labels[a, 0] = None
    core = size
    for i in range(len(lengths)):
        labels[size, size] = (i, 0)
        labels[size, size+1] = labels[size+1, size] = None
        size += 2
    for a in range(1, size):
        labels.setdefault((a, a), None)

    def witness(word):
        path = [0] + [a for i, b in enumerate(word) for a in lanes[i][b]]
        arcs = dict(zip(path, path[1:]+[0], strict=True))
        for i, b in enumerate(word):
            a = core+2*i
            if b or not word[(i+1) % len(word)]:
                arcs[a], arcs[a+1] = a+1, a
        result = {(a, arcs.get(a, a)) for a in range(size)}
        assert {v for _, v in result} == set(range(size))
        for e in result:
            if labels[e] is not None:
                j, b = labels[e]
                assert word[j] == b
        return result

    for i, cut in enumerate(cuts):
        assert sum(1-2*(v % 2) for v in cut) == 1
        exits = [labels[u, v] for u, v in labels if 2*u in cut and 2*v+1 not in cut]
        assert sorted(exits) == [(i, 0), (i, 1)]
    return size, core, labels, cuts, witness


def adjacency(arcs):
    adj = defaultdict(set)
    for u, v in arcs:
        adj[2*u].add(2*v+1)
        adj[2*v+1].add(2*u)
    assert max(map(len, adj.values())) <= 3
    return adj


def distances(adj, starts):
    d = dict.fromkeys(starts, 0)
    queue = deque(starts)
    while queue:
        v = queue.popleft()
        for u in adj[v]:
            if u not in d:
                d[u] = d[v]+1
                queue.append(u)
    return d


def measure(lengths, all_pairs):
    m = len(lengths)
    h, core, labels, cuts, witness = graph(lengths)
    full = adjacency(labels)
    first, last = witness([0]*m), witness([1]*m)
    extreme = adjacency(first | last)
    cycle = distances(extreme, {0})
    assert set(cycle) == set(range(2*core))
    assert all(len(extreme[v]) == 2 for v in cycle)
    longest = 0
    for i in range(m):
        a, b = [{v for (r, c), name in labels.items() if name == (i, k)
                 for v in (2*r, 2*c+1)} for k in (0, 1)]
        def gap(adj):
            d = distances(adj, a)
            return min(d[v] for v in b if v in d)
        assert gap(full) == 4
        expected = 4+4*min(sum(t+1 for t in lengths[:i]), sum(t+1 for t in lengths[i+1:]))
        assert gap(extreme) == expected
        longest = max(longest, expected)
    if not all_pairs:
        return h, longest
    assignments = list(product(range(2), repeat=m))
    records = {w: witness(w) for w in assignments}
    checks = retired = reverse = 0
    for x, y in combinations(assignments, 2):
        pair = adjacency(records[x] | records[y])
        left = set(range(2*h))
        pieces = []
        while left:
            piece = set(distances(pair, {min(left)}))
            left -= piece
            pieces.append(piece)
        for i, cut in enumerate(cuts):
            if x[i] == y[i]:
                continue
            found = False
            for p in pieces:
                excess = sum(1-2*(v % 2) for v in p & cut)
                if len(p) == 2:
                    assert excess <= 0
                    retired += 1
                if excess > 0:
                    found = True
                    assert sum(2*(v % 2)-1 for v in p-cut) == excess
                    for w in (x, y):
                        assert any(2*u in p & cut and 2*v+1 in p-cut
                                   and labels[u, v] == (i, w[i]) for u, v in records[w])
                    reverse += len(p-cut) < len(p & cut)
            assert found
            checks += 1
    return len(records), checks, retired, reverse, longest


def branch_check():
    # Exercise the local probability calculation for every split of a
    # small family. X is the rational A/m. Clear denominators.
    cases = 0
    for m in range(1, 8):
        for h in range(m, 8*m+1):
            A = 16*(m+3*h)
            for n in range(1, 2**m+1):
                for yes in range(n+1):
                    no = n-yes
                    if no*(A+m) >= A*n:
                        assert no > 0
                    else:
                        assert yes > 0 and yes*(A+m) >= m*n
                    cases += 1
    return cases


if __name__ == "__main__":
    print("words, pair-bit checks, shared-edge checks, reversals, longest",
          measure([1, 1, 2, 20, 1, 2], True))
    for m in (9, 63, 255):
        print("groups, side, maximum distance in two witnesses", m,
              *measure([1]*(m//2) + [m] + [1]*(m//2), False))
    print("edge response splits", branch_check())
