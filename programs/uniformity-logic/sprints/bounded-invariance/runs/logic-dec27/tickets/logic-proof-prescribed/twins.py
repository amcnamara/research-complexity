"""Finite two-variable color checks and an adverse pair of views."""
from itertools import combinations, product
from random import Random


def colors(g, root, depth):
    # One vertex has a given unary color. For each distinct second vertex
    # record just which color/adjacency tests have an existential witness.
    kinds = [int(i == root) for i in range(len(g))]
    for _ in range(depth):
        nxt = []
        for i, row in enumerate(g):
            obs = frozenset((j in row, t) for j, t in enumerate(kinds) if i != j)
            # Keep the observations themselves for cross-graph equality.
            nxt.append((kinds[i], obs))
        kinds = nxt
    return kinds


def allowed(g, p, t):
    return {j in g[p] for j, color in enumerate(t) if j != p and color == t[p]}


def clone(g, p, h):
    q = len(g)
    new = [set(ns) for ns in g] + [set(g[p])]
    if h:
        new[q].add(p)
    for i in new[q]:
        new[i].add(q)
    return new


def instance(g, roots, depth, counters):
    types = [colors(g, i, depth) for i in roots]
    candidates = set(range(len(g))) - set(roots)
    for p in candidates:
        permitted = [allowed(g, p, t) for t in types]
        both = set.intersection(*permitted)
        if not both:
            # At least one ordered pair of views isolates p, even where
            # every separate view admits a similar vertex.
            i = next(i for i, a in enumerate(permitted) if False not in a)
            j = next(i for i, a in enumerate(permitted) if True not in a)
            assert all(v == p or types[i][v] != types[i][p] or types[j][v] != types[j][p]
                       for v in range(len(g)))
            counters[0] += 1
            counters[1] += int(all(permitted))
            continue
        differs = all(any(t[p] != t[y] for t in types) for y in candidates - {p})
        counters[2] += int(differs)
        for h in both:
            cg = clone(g, p, h)
            for root, t in zip(roots, types):
                assert colors(cg, root, depth) == t + [t[p]]
            counters[3] += 1


def finite():
    counters = [0]*4
    graphs = cases = 0
    for n in range(3, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(2**len(pairs)):
            g = [set() for _ in range(n)]
            for i,(x,y) in enumerate(pairs):
                if mask >> i & 1:
                    g[x].add(y)
                    g[y].add(x)
            for roots in combinations(range(n), 2):
                for depth in [1,2]:
                    instance(g, roots, depth, counters)
                    cases += 1
            graphs += 1
    print("graphs", graphs, "view sets", cases, "counts", counters)
    # With many marked roots all global types can be distinct.
    rng = Random(431)
    extra = [0]*4
    for _ in range(12):
        g = [set() for _ in range(50)]
        for i, j in combinations(range(50), 2):
            if rng.getrandbits(1):
                g[i].add(j)
                g[j].add(i)
        instance(g, range(12), 1, extra)
    assert extra[2] > 0
    print("larger samples", extra)


def adverse():
    # Views see classes {p,x} and {p,y}. They require opposite incidences.
    # Here the marks simply color a three-point table for the abstract rule.
    g = [{2}, set(), {0}]
    assert allowed(g, 0, (0,0,1)) == {False}
    assert allowed(g, 0, (0,1,0)) == {True}
    # If three pair colors were available, pairwise intersection would fail.
    sets = [{0,1},{1,2},{0,2}]
    assert all(x & y for x,y in product(sets, repeat=2))
    assert not set.intersection(*sets)


def pad():
    for z in range(1, 25):
        for k in range(1, 129):
            m = (2*k+1) << z
            decoded = (m & -m).bit_length()-1
            assert (decoded, (m >> decoded)//2) == (z,k)
    for n in range(1, 100000):
        k = n.bit_length()
        assert 2**(k-1) < n+1 <= 2**k


if __name__ == "__main__":
    finite()
    adverse()
    pad()
