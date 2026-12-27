"""Check the six-cycle witnesses. Uses only the standard library and contacts.py."""

from collections import Counter
from random import Random

from contacts import check, extract, graph, layers


def edge(i, j):
    return min(i, j), max(i, j)


def sides(polygon):
    return frozenset(edge(a, b) for a, b in zip(polygon, polygon[1:] + polygon[:1]))


def torus(m):
    def v(i, j, a):
        return ((i % m) * m + j % m) * 4 + a

    edges = set()
    for i in range(m):
        for j in range(m):
            edges.update(sides([v(i, j, a) for a in range(4)]))
            edges.add(edge(v(i, j, 0), v(i+1, j, 2)))
            edges.add(edge(v(i, j, 1), v(i, j+1, 3)))
    return graph(4*m*m, edges)


def build(h):
    """Base with enough additional C6 components to score exactly half."""
    n = 0
    ports = {}
    winners = {}
    for v, adj in enumerate(h):
        assert len(adj) == 3
        for j, w in enumerate(sorted(adj)):
            s, t = n+1+j, n+1+(j+1) % 3
            a, b, c = range(n+4+3*j, n+7+3*j)
            ports[v, w] = a, b
            winners[sides([n, s, a, b, c, t])] = {s}
        n += 13
    for v, w in ports:
        if v < w:
            a, b = ports[v, w]
            d, e = ports[w, v]
            winners[sides([a, b, n, d, e, n+1])] = {n, n+1}
            n += 2
    assert n == 16*len(h) and len(h) % 6 == 0
    for _ in range(4*len(h)//6):
        winners[sides(list(range(n, n+6)))] = set(range(n, n+6))
        n += 6
    edges = Counter(e for f in winners for e in f)
    g = graph(n, edges)
    private = {f: min(e for e in f if edges[e] == 1) for f in winners}
    assert len(set(private.values())) == len(winners)
    assert len(edges) == 25*len(h) and n == 20*len(h)
    return g, winners, private, set(edges)


def cycles(g):
    """All simple cycles of length at most six, without assuming the claimed structure."""
    found = set()

    def extend(path):
        for y in g[path[-1]]:
            if y == path[0] and len(path) >= 3:
                found.add(sides(path))
            if len(path) < 6 and y > path[0] and y not in path:
                extend(path+[y])

    for x in range(len(g)):
        extend([x])
    return found


def succeeds(g, r):
    _, b, c = layers(g, r)
    return any(g[x] <= b for x in c)


def cover(n, edges, switch):
    return graph(2*n, ((i+p*n, j+(p ^ int((i, j) in switch))*n)
                       for i, j in edges for p in range(2)))


def inspect_lift(g, winners, edges, switch):
    n = len(g)
    lifted = cover(n, edges, switch)
    kept = {f for f in winners if len(f & switch) % 2 == 0}
    faces = Counter(frozenset(edge(i % n, j % n) for i, j in face)
                    for face in cycles(lifted))
    assert faces == Counter({f: 2 for f in kept})
    expected = {x+p*n for f in kept for x in winners[f] for p in range(2)}
    observed = {x for x in range(2*n) if succeeds(lifted, x)}
    assert observed == expected
    for x in range(2*n):
        assert {y % n for y in lifted[x]} == g[x % n]
        assert len(lifted[x]) == len(g[x % n])
    assert (len(observed) == n) == (len(kept) == len(winners))
    return lifted


def words(g, lifted, allowed):
    """Compare all incomplete flags with actual returns on one sheet.
    A return of length <= 6 has only backtracks or is a simple six-cycle.
    """
    total = 0

    def visit(p, x):
        nonlocal total
        total += 1
        closes = p[-1] == p[0]
        flagged = closes and (len(p) != 7 or len(set(p)) != 6 or sides(p[:-1]) <= allowed)
        assert flagged == (x == p[0])
        if len(p) < 7:
            for y in lifted[x]:
                visit(p+[y % len(g)], y)

    for r in range(len(g)):
        visit([r], r)
    return total


def test(h, all_edges=False):
    g, winners, private, edges = build(h)
    n = len(g)
    assert cycles(g) == set(winners)
    expected = set().union(*winners.values())
    assert len(expected) == sum(map(len, winners.values())) == n//2
    assert expected == {x for x in range(n) if succeeds(g, x)}
    assert len(set().union(*winners.keys())) == len(edges)
    frequency = Counter()
    for f, roots in winners.items():
        if len(roots) == 6:
            continue
        for x in roots:
            _, b, _ = layers(g, x)
            frequency[len(b)] += 1
            assert len(b) == (5 if len(roots) == 1 else 4)
    print(f"h={len(h)}, base order={n}, edges={len(edges)}, faces={len(winners)}, "
          f"votes={len(expected)}, unpadded winners by second layer={dict(frequency)}")
    if all_edges:
        scores = Counter()
        for e in sorted(edges):
            lift = inspect_lift(g, winners, edges, {e})
            scores[sum(succeeds(lift, x) for x in range(len(lift)))] += 1
        print("one edge crossed, scores", dict(sorted(scores.items())))
        rng = Random(63)
        masks = [set(), edges]
        masks += [{e for e in sorted(edges) if rng.randrange(10) < k}
                  for k in (3, 6, 8, 9)]
        tested = 0
        for allowed in masks:
            switch = {private[f] for f in winners if not f <= allowed}
            lift = inspect_lift(g, winners, edges, switch)
            tested += words(g, lift, allowed)
        print("walk comparisons", tested)
        for rset in winners.values():
            if len(rset) == 1:
                r = next(iter(rset))
                break
        f = next(f for f in winners if winners[f] == {r})
        on = cover(n, edges, set())
        # Keep even the labels in the marked two-ball the same.
        c = next(x for x in layers(g, r)[2] if g[x] <= layers(g, r)[1])
        crossed = next(e for e in f if c in e)
        assert sum(crossed in face for face in winners) == 1
        off = cover(n, edges, {crossed})
        a = extract(on, r)
        b = extract(off, r)
        assert a[:-1] == b[:-1] and len(a[3]) == 5 and not a[2]
        assert a[-1] == b[-1] | {((False, False), (True, True), False)}
        assert len(a[-1]) == len(b[-1]) + 1
        stats = Counter()
        check(on, stats, [r])
        check(off, stats, [r])
        print("signature change", a[-1] - b[-1])


def replacements():
    """Compare full root records on the grid expansion and a bounded component control."""
    def hist(h):
        g, _, _, _ = build(h)
        answer = Counter()
        for r in range(len(g)):
            a, b, _ = layers(g, r)
            inner = (len(a), tuple(sorted((len(g[x]), tuple(sorted(
                len(g[y]) for y in g[x] & b))) for x in a)))
            # No lateral edges or repeated children by the cycle checks.
            answer[inner, extract(g, r)[-1]] += 1
        return answer

    small = hist(k33())
    large = hist(torus(3))
    assert {t: 6*c for t, c in small.items()} == large
    print("distinct records in both replacements", len(small))


def k33():
    return graph(6, [(x, y) for x in range(3) for y in range(3, 6)])


if __name__ == "__main__":
    test(k33(), True)
    for m in (3, 6, 12):
        test(torus(m))
    replacements()
