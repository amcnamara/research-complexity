"""Finite controls for fixed bipartite pairing patterns."""
from collections import Counter
from itertools import combinations, product

from corners import bit, sources


def submasks(v):
    a = v
    while a:
        yield a
        a = (a-1) & v
    yield 0


def edges(graph, w):
    return [(i, j) for i, j in product(range(w), repeat=2) if graph >> (w*i+j) & 1]


def pattern(graph, w):
    e = edges(graph, w)
    # Compute induced matchings directly by inspecting the induced edge set.
    matchings = [[] for _ in range(w+1)]
    for k in range(1, w+1):
        for sub in combinations(range(len(e)), k):
            l, r = (set(e[i][side] for i in sub) for side in (0, 1))
            if len(l) == len(r) == k and sum(x in l and y in r for x, y in e) == k:
                matchings[k].append(sum(1 << i for i in sub))
    size = max(k for k in range(1, w+1) if matchings[k])
    rank = []
    for state in range(1 << len(e)):
        cuts = [any(s & state == s for s in group) for group in matchings[1:]]
        rho = sum(cuts)
        assert cuts == [k < rho for k in range(w)]
        rank.append(rho)
    return e, size, rank, matchings


def bisect(r, d, t):
    # One NOT on a shared gated threshold per depth. No negated raw inputs.
    q = r.bit_length()
    n = 1 << q
    flags = [True]
    trace = []
    for i in range(q):
        step = n >> (i+1)
        high = any(flag and d >= (2*k+1)*step for k, flag in enumerate(flags))
        low = not high
        flags = [val for flag in flags for val in (flag and low, flag and high)]
        trace.append(high)
    assert sum(flags) == 1 and flags[d]
    result = any(flag and t >= k+1 for k, flag in enumerate(flags))
    return result, tuple(trace)


def structural(w):
    sizes = Counter()
    labelings = tests = 0
    for graph in range(1, 1 << (w*w)):
        e, r, rank, matchings = pattern(graph, w)
        sizes[r] += 1
        # Neighbor lists are computed in the original pattern, before marking.
        blocked = []
        for x, y in e:
            blocked.append(sum(1 << t for t, (u, v) in enumerate(e)
                               if (x, v) in e or (u, y) in e))
        all_edges = (1 << len(e))-1
        for high in range(all_edges+1):
            for good in submasks(all_edges ^ high):
                labelings += 1
                clash = any((high & b) and (good >> k & 1)
                            for k, b in enumerate(blocked))
                if not clash:
                    assert (rank[high | good] > rank[high]) == bool(good)
                a, b = rank[high], rank[high | good]
                for j in range(r+1):
                    ok = a >= j+1 or (a >= j and (clash or b >= j+1))
                    assert ok == (2*a + bool(good) >= 2*j+1)
                    tests += 1
        # A decision error is possible if matching ignores fixed crosses.
        for pack in matchings[r]:
            selected = [v for i, v in enumerate(e) if pack >> i & 1]
            for u, v in e:
                assert sum(x == u or y == v for x, y in selected) <= 1
    print("side, patterns by r, labelings, odd cuts", w, dict(sizes), labelings, tests)


def literal(w, m, seeds):
    # For each grid value compute A, B, G, f and h independently on the full grid.
    # Intersect the flags with the active incidence pattern afterwards.
    masks = []
    for graph in range(1, 1 << (w*w)):
        e, r, rank, matchings = pattern(graph, w)
        order = [1 << (w*i+j) for i, j in e]
        table = {sum(v for i, v in enumerate(order) if mask >> i & 1): value
                 for mask, value in enumerate(rank)}
        masks.append((graph, r, table))
    positions = list(product(range(w), repeat=2))
    total = 0
    for a, b, g, f in seeds:
        for z in product(range(1 << m), repeat=2*w):
            A = B = G = F = 0
            for i, j in positions:
                x, y = z[i], z[w+j]
                t = 1 << (w*i+j)
                A |= t * bit(a, x | y)
                B |= t * bit(b, x & y)
                G |= t * bit(g, x & y)
                F |= t * (bit(a, x | y) or bit(f, x & y))
            for graph, _, table in masks:
                result = bool(A & graph) or table[G & graph] < table[(G | B) & graph]
                assert result == bool(F & graph)
                total += 1
    print("literal pattern tests", w, m, total)


def triples():
    """The three-partite variant, with every nonempty set of triples."""
    universe = list(product(range(2), repeat=3))
    ncases = 0
    counts = Counter()
    for code in range(1, 1 << len(universe)):
        edges = [e for i, e in enumerate(universe) if code >> i & 1]
        neighborhoods = [sum(1 << i for i, e in enumerate(edges)
                             if any(x == y for x, y in zip(e, f))) for f in edges]
        # A selected packing is valid iff every original triple touches at most one.
        full = (1 << len(edges))-1
        valid = [u for u in submasks(full)
                 if all((u & adj).bit_count() <= 1 for adj in neighborhoods)]
        ranks = [max(u.bit_count() for u in valid if (u & v) == u) for v in range(full+1)]
        counts[ranks[-1]] += 1
        for high in range(full+1):
            for good in submasks(full ^ high):
                ncases += 1
                if all(not (a & high and a & good) for a in neighborhoods):
                    assert (ranks[high | good] > ranks[high]) == bool(good)
    return dict(counts), ncases


def disjoint_control():
    # The crossed joins are missing. Directly reusing one guard can fail.
    a, b, g, f = 8, 10, 12, 10
    x = y = [1, 2]
    e = [(0, 0), (1, 1)]
    low = any(bit(a, x[i] | y[j]) for i, j in e)
    high = any(bit(g, x[i] & y[j]) for i, j in e)
    upper = any(bit(b, x[i] & y[j]) for i, j in e)
    assert not (low or (upper and not high))
    assert any(bit(f, x[i] & y[j]) for i, j in e)


if __name__ == "__main__":
    for r in range(1, 65):
        transcripts = set()
        for d, t in product(range(r+1), repeat=2):
            ok, trace = bisect(r, d, t)
            assert ok == (t > d)
            transcripts.add(trace)
        assert len(transcripts) == r+1
    print("checked every ordered rank pair for r from 1 through 64")
    for side in (1, 2, 3):
        structural(side)
    literal(2, 2, sources(2))
    literal(3, 2, [(8, 10, 12, 10)])
    disjoint_control()
    print('triple patterns by r, labelings', triples())
