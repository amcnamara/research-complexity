"""Structural controls for the short-cycle edge restriction. Standard library only."""

from collections import Counter
from itertools import combinations, permutations


def edge(u, v):
    assert u != v
    return (u, v) if u < v else (v, u)


def subcubic(n, edges):
    degrees = Counter(v for e in edges for v in e)
    return all(0 <= i < n and d <= 3 for i, d in degrees.items())


def representatives(n):
    """One member per vertex-permutation orbit, including disconnected graphs."""
    pairs = list(combinations(range(n), 2))
    bit = {e: 1 << i for i, e in enumerate(pairs)}
    seen = set()
    for mask in range(1 << len(pairs)):
        if mask in seen:
            continue
        g = frozenset(e for e in pairs if mask & bit[e])
        if not subcubic(n, g):
            continue
        for perm in permutations(range(n)):
            seen.add(sum(bit[edge(perm[u], perm[v])] for u, v in g))
        yield g


def distances(g, x, limit):
    dist = {x: 0}
    for i in range(limit):
        for u, v in g:
            if dist.get(u) == i:
                dist.setdefault(v, i + 1)
            if dist.get(v) == i:
                dist.setdefault(u, i + 1)
    return dist


def induced(g, vertices):
    return {e for e in g if e[0] in vertices and e[1] in vertices}


def ball(g, x, r):
    vertices = set(distances(g, x, r))
    return vertices, induced(g, vertices)


def short_edges(g, r):
    return frozenset((u, v) for u, v in g if v in distances(g - {(u, v)}, u, 2 * r))


def overlays(n, g, r):
    """Compare vertex identities and every edge, before forgetting the labels."""
    loose = g - short_edges(g, r)
    sides = {(e, v, d): ball(g - {e}, v, d) for e in loose for v in e for d in range(r)}
    trials = 0
    for cut_size in range(len(loose) + 1):
        for cut in combinations(loose, cut_size):
            a = g.difference(cut)
            for x in range(n):
                # Rooted ball and each view omitting one named free incidence.
                for omit in [None] + [e for e in cut if x in e]:
                    t = r if omit is None else r - 1
                    da = distances(a, x, t)
                    vertices, edges = set(da), induced(a, da)
                    for e in cut:
                        if e == omit:
                            continue
                        for u, v in (e, e[::-1]):
                            if u not in da or da[u] >= t:
                                continue
                            more, links = sides[e, v, t - da[u] - 1]
                            assert vertices.isdisjoint(more), (g, cut, x, omit, e)
                            vertices.update(more)
                            edges.update(links)
                            edges.add(e)
                    assert (vertices, edges) == ball(g - {omit}, x, t), (g, cut, x, omit)
                    trials += 1
    return trials


def cutoff():
    for r in range(1, 11):
        for length in (2 * r, 2 * r + 1):
            path = {(u, u + 1) for u in range(length)}
            cycle = path | {(0, length)}
            before, after = ball(path, r, r), ball(cycle, r, r)
            assert before[0] == after[0]
            assert (after[1] - before[1]) == ({(0, length)} if length == 2 * r else set())
            assert short_edges(cycle, r) == (cycle if length == 2 * r else set())
    # Both new edges can be far individually and yet fail as a pair.
    path = {(0, 1), (1, 2), (2, 3)}
    first, second = (0, 4), (3, 4)
    assert not short_edges(path | {first}, 2) and not short_edges(path | {second}, 2)
    assert len(short_edges(path | {first, second}, 2)) == 5
    print("20 cutoff tests and an unsafe simultaneous pair")


def profile_one(n, g):
    # For <=3 neighbours, their number and internal edge count determine the rooted type.
    return Counter((len(v) - 1, len(e) - len(v) + 1)
                   for v, e in (ball(g, x, 1) for x in range(n)))


def diamonds():
    for copies in (1, 2, 3, 5, 100):
        n = 4 * copies
        core = set()
        for i in range(0, n, 4):
            core.update(set(combinations(range(i, i + 4), 2)) - {(i, i + 3)})
        target = Counter({(3, 1): 2 * copies, (3, 2): 2 * copies})
        links = {edge(i + 3, (i + 4) % n) for i in range(0, n, 4)}
        full = core | links
        assert subcubic(n, full)
        assert (short_edges(full, 1) == core) == (copies > 1)
        assert (profile_one(n, full) == target) == (copies > 1)
        if copies == 1:
            assert all(profile_one(n, g) != target for g in representatives(n))
        else:
            # Only score degree-three roots with one neighbour edge if the
            # count of roots with two such edges reaches the fixed cap four.
            hist = profile_one(n, full)
            score = hist[3, 1] if min(4, hist[3, 2]) == 4 else 0
            assert 2 * score == n
    print("one diamond fails, 2, 3, 5 and 100 copies pass including the capped half test")


def large_switches():
    """Two saturated partial matchings at R=2, just above the independent cutoff."""
    r = 2
    m = 9 * (3 * 2 ** (2 * r) - 2) + 1
    assert m == 415
    # One vacant vertex with two stubs in a symmetric orbit. Subdivide a
    # reserve edge of the (m-1)-cycle to use both without adding a loop.
    ring = {edge(i, (i + 1) % (m - 1)) for i in range(m - 1)}
    full = (ring - {(0, 1)}) | {(0, m - 1), (1, m - 1)}
    assert not short_edges(full, r)
    assert Counter(v for e in full for v in e) == Counter({v: 2 for v in range(m)})
    for x in range(m):
        vs, es = ball(full, x, r)
        assert (len(vs), len(es)) == (5, 4)

    # Distinct sides. In each module, x=0 and y=4 are distance four
    # apart. Each y carries a triangle on a separate arm. Before linking,
    # x and y respectively offer one and two children at depth one.
    def chain(order):
        vertices = [(i, p) for i in order for p in range(8)]
        adj = {u: set() for u in vertices}
        for i, j in zip(order, order[1:] + order[:1], strict=True):
            for a, b in [*((p, p + 1) for p in range(7)), (5, 7)]:
                adj[i, a].add((i, b))
                adj[i, b].add((i, a))
            adj[i, 0].add((j, 4))
            adj[j, 4].add((i, 0))
        return adj

    def local(adj, x):
        vs = {x} | adj[x] | {v for u in adj[x] for v in adj[u]}
        return vs, {edge(u, v) for u in vs for v in adj[u] & vs}

    # Proposed direct link on last module alone would create a 5-cycle.
    unsafe = chain([m - 1])
    assert len(local(unsafe, (m - 1, 2))[1]) == 5
    # Exchange x[0]-y[1] with the blocked pair. All other links unchanged.
    order = [0, m - 1, *range(1, m - 1)]
    repaired = chain(order)
    assert (1, 4) not in repaired[0, 0] and (m - 1, 4) in repaired[0, 0]
    assert (1, 4) in repaired[m - 1, 0]
    # Compare every induced ball via the explicit map to a five-module cycle.
    small = chain(list(range(5)))
    index = {i: k % 5 for k, i in enumerate(order)}

    def project(v):
        return index[v[0]], v[1]

    for x in repaired:
        assert len(repaired[x]) <= 3
        vs, es = local(repaired, x)
        expected_v, expected_e = local(small, project(x))
        assert len(vs) == len(expected_v) and {project(u) for u in vs} == expected_v
        assert {edge(project(u), project(v)) for u, v in es} == expected_e
    assert len(local(repaired, (m - 1, 2))[1]) == 4
    print(f"{m} symmetric and {len(repaired)} asymmetric post-switch balls")


def run():
    counts = Counter()
    by_size = []
    for n in range(7):
        graphs = list(representatives(n))
        by_size.append(len(graphs))
        for g in graphs:
            for r in (1, 2, 3):
                counts[r] += overlays(n, g, r)
    print("unlabelled subcubic graphs by size 0..6", by_size)
    print("exact overlay checks by radius", dict(counts))
    cutoff()
    diamonds()
    large_switches()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run the checks.")
    run()
