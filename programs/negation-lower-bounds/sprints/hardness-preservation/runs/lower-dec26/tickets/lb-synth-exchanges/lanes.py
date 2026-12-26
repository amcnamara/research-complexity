"""Two complementary witnesses versus the full bipartite graph.
Enumerate tiny boundary tables, then check the closed-form witnesses.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def parts(edges):
    adj = defaultdict(set)
    for x, y in edges:
        adj[x].add(y)
        adj[y].add(x)
    while adj:
        active = [next(iter(adj))]
        block = set()
        while active:
            x = active.pop()
            if x not in block:
                block.add(x)
                active.extend(adj.pop(x))
        yield block


def boundary(t):
    # Right terminals on the way in, left terminals on the way out.
    left_in = 1 if t == "start" else 2
    right_out = 1 if t == "end" else 2
    masks = []
    for prev in range(1 if t == "start" else 4):
        for nxt in range(1 if t == "end" else 4):
            x = list(range(left_in))
            y = list(range(right_out))
            edges = set(product(x, y))
            for a in range(2):
                if t != "start" and not prev >> a & 1:
                    y.append(2+a)
                    edges.add((a, 2+a))
                if t != "end" and not nxt >> a & 1:
                    x.append(2+a)
                    edges.add((2+a, a))
            count = 0
            if len(x) == len(y):
                count = sum(set(zip(x, p)) <= edges for p in permutations(y))
            before = 1 if t == "start" else prev.bit_count()
            after = 1 if t == "end" else nxt.bit_count()
            expected = (1, 1, 2)[before] if before == after else 0
            assert count == expected
            masks.append(count)
    return len(masks), sum(masks)


def example(m):
    # 0 denotes the root. Each lane has labels u,w,v.
    def name(i, b, j):
        return 1 + 6*i + 3*b + j

    def arc(x, y):
        return (2*x, 2*y+1)

    n = 6*m+1
    pins = {arc(i, i) for i in range(1, n)}
    marked = {}
    label = {}
    for i in range(m):
        for b in range(2):
            u, w, v = [name(i, b, j) for j in range(3)]
            marked[i, b] = {arc(u, w), arc(w, v)}
            for edge in marked[i, b]:
                for x in edge:
                    assert x not in label
                    label[x] = (i, b)
            if i == 0:
                pins.add(arc(0, u))
            if i == m-1:
                pins.add(arc(v, 0))
            else:
                pins.update(arc(v, name(i+1, c, 0)) for c in range(2))
    variable = set.union(*marked.values())
    all_edges = pins | variable
    assert max(Counter(x for e in all_edges for x in e).values()) <= 3

    def witness(word):
        seq = [0] + [name(i, b, j) for i, b in enumerate(word) for j in range(3)]
        M = {arc(x, y) for x, y in zip(seq, seq[1:]+[0])}
        M.update(arc(x, x) for x in range(n) if x not in seq)
        assert M <= all_edges and len(M) == n
        assert len({x for e in M for x in e}) == 2*n
        assert M & variable == set.union(*(marked[i, b] for i, b in enumerate(word)))
        return M

    # Full-graph joins use only the incoming boundary of each layer.
    seen = set()
    for i in range(m):
        x = 0 if not i else name(i-1, 0, 2)
        for b in range(2):
            u = name(i, b, 0)
            assert arc(x, u) in pins and arc(u, u) in pins
            assert label[2*u] == (i, b)
        path = {2*x, *(z for b in range(2) for z in arc(name(i, b, 0), name(i, b, 0)))}
        assert len(path) == 5 and seen.isdisjoint(path)
        seen |= path

    for word in product(range(2), repeat=m):
        A, B = witness(word), witness(tuple(1-b for b in word))
        pin_paths = list(parts((A ^ B) & pins))
        ends = [sorted(label[x] for x in C if x in label) for C in pin_paths]
        assert len(ends) == 4*m and all(len(e) == 2 for e in ends)
        good = [(a, b) for (a, x), (b, y) in ends if a == b and x != y]
        assert sorted(good) == [(0, 0), (m-1, m-1)]
        cut = {e for e in A | B if min(e) >= 2}
        components = list(parts(cut))
        assert len(components) == 2
        for C in components:
            assert len({b ^ word[i] for x in C if x in label for i, b in [label[x]]}) == 1
    return 2**m


if __name__ == "__main__":
    print("boundary assignments, completions", [boundary(k) for k in ("start", "mid", "end")])
    print("ordered complementary pairs", sum(example(m) for m in range(1, 11)))
