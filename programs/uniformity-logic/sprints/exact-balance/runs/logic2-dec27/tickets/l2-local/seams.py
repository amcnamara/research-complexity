"""Positive and negative controls for pasting along a bounded edge cut."""
from collections import Counter
from checks import cutoff, distances, graph, pairs, union


def comb(m):
    # Spine 0..m-1. Leaf m+i at i. Extra leaf 2m at 0 and one isolate.
    return graph(2*m+2, [(i, i+1) for i in range(m-1)] +
                 [(i, m+i) for i in range(m)] + [(0, 2*m)])


def rooted_tree(g, v, depth, allowed, parent=None):
    if not depth:
        return ()
    return tuple(sorted(rooted_tree(g, w, depth-1, allowed, v)
                        for w in g[v] if w in allowed and w != parent))


def marked_comb(m, q, j):
    g = comb(m)
    prefix = {x for x in range(j+1)} | {x+m for x in range(j+1)} | {2*m}
    suffix = set(range(2*m+1)) - prefix
    cut = [(v, w) for v in prefix for w in g[v] if w in suffix]
    assert cut == [(j, j+1)]
    charge = sum(1 if len(g[v]) == 1 else -1 for v in prefix)
    return (rooted_tree(g, j, 2*q, prefix),
            rooted_tree(g, j+1, 2*q, suffix), charge)


def splice(m, j, ell, copies):
    """Cut the two spine edges. Insert whole additional blocks in between."""
    g = comb(m)
    core = range(j+1, ell+1)

    def part(spine):
        return {x for i in spine for x in (i, i+m)}

    left = part(range(j+1)) | {2*m}
    mid = part(core)
    right = part(range(ell+1, m)) | {2*m+1}
    blocks = [left] + [mid]*copies + [right]
    graph_edges, source = [], []
    for b, block in enumerate(blocks):
        idmap = {x: len(source)+a for a, x in enumerate(sorted(block))}
        source.extend(sorted(block))
        graph_edges.extend((idmap[x], idmap[y]) for x in block for y in g[x]
                           if y in block and x < y)
        if b:
            entry = ell+1 if block is right else j+1
            graph_edges.append((exit_id, idmap[entry]))
        if block is not right:
            exit_id = idmap[j if block is left else ell]
    return graph(len(source), graph_edges), source


def repeated():
    q, m = 3, 56
    g = comb(m)
    assert len(g)-1 >= cutoff(q)
    checked = Counter()
    for j, ell in ((9, 17), (11, 29), (16, 47)):
        a = marked_comb(m, q, j)
        assert a == marked_comb(m, q, ell) and a[-1] == 1
        for copies in (1, 2, 3, 7):
            h, source = splice(m, j, ell, copies)
            assert len(h) == len(g) + (copies-1)*2*(ell-j)
            assert Counter(map(len, h))[0] == 1 and max(map(len, h)) == 3
            assert 2*sum(len(row) == 1 for row in h) == len(h)
            for x, y in enumerate(source):
                assert rooted_tree(h, x, q, range(len(h))) == rooted_tree(g, y, q, range(len(g)))
                checked["balls"] += 1
            checked["graphs"] += 1
    print("repeated section", dict(checked))


def marginal_failure():
    # Each shore has a matching on four vertices, each endpoint of one cut edge.
    def join(order):
        return graph(8, [(0, 1), (2, 3), (4, 5), (6, 7)] +
                     [(x, y+4) for x, y in enumerate(order)])

    a = join((0, 1, 2, 3))
    b = join((0, 2, 1, 3))
    assert all(len(row) == 2 for g in (a, b) for row in g)
    assert max(d for d in distances(a, 0).values() if d < float("inf")) == 2
    assert max(distances(b, 0).values()) == 4
    scores = []
    for g in (a, b):
        h = union(g, g, g, pairs(24))
        assert len(h) == 48 and len(h) >= 2*cutoff(4)
        scores.append(sum(sum(d == 2 for d in distances(h, x).values()) >= 2
                          for x in range(len(h))))
    assert scores == [0, 24]
    print("separate endpoint views", scores, "on 48 vertices")


if __name__ == "__main__":
    repeated()
    marginal_failure()
