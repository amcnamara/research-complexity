"""Small affine controls, cross orders and the two residual edge counts."""

from itertools import combinations, permutations, product


def subsets(s):
    for r in range(len(s) + 1):
        yield from map(frozenset, combinations(s, r))


def affine(n):
    R = frozenset(product(range(3), repeat=n))
    edges, lines = {}, {}
    for a, b in combinations(R, 2):
        t = tuple((-i-j) % 3 for i, j in zip(a, b))
        d = tuple((i-j) % 3 for i, j in zip(a, b))
        color = min(d, tuple(-i % 3 for i in d))
        line = frozenset([a, b, t])
        assert len(line) == 3 and lines.setdefault(line, color) == color
        edges[frozenset([a, b])] = color
    S = frozenset(lines.values())
    assert len(S) * 2 == len(R)-1
    assert 3*len(lines) == len(edges)
    for i in R:
        incident = [e for e in lines if i in e]
        assert len(incident) == len(S) == len({lines[e] for e in incident})
        assert all(e & d == {i} for e, d in combinations(incident, 2))
    return R, S, edges, lines


def projections():
    R, S, edges, lines = affine(2)

    def low(X, e):
        c = {lines[e]}
        return X, e, R-X-e, c

    def high(C, d):
        c = S-{lines[d]}
        return R-C, C | d, R-d, c

    def controls(v, p, q, colors):
        K = any(a <= v and a <= p and s in colors for a, s in edges.items())
        L = all(a & v or a & q or s in colors for a, s in edges.items())
        return K, L

    images = orders = 0
    for e in lines:
        for X in subsets(R-e):
            l, h = low(X, e), high(X, e)
            assert controls(*l) == controls(*h) == (False, True)
            assert not l[0] & e and e <= h[0]
            for a in subsets(e):
                if len(a) >= 2:
                    assert controls(l[0] | a, *l[1:]) == (True, True)
                    assert controls(h[0] - a, *h[1:]) == (False, False)
            images += 2
    for i in R:
        for e, d in permutations((e for e in lines if i in e), 2):
            rest = R-e-d
            for x in subsets(rest):
                for c in subsets(rest-x):
                    X, C = x | (d-{i}), c | (e-{i})
                    assert all(a <= b for a, b in zip(low(X, e), high(C, d)))
                    orders += 1
    print(images, "images,", orders, "ordered comparisons")
    assert (images, orders) == (1536, 8748)


def residual():
    tests = 0
    for n in range(4, 7):
        edges = list(map(frozenset, combinations(range(n), 2)))
        for graph in subsets(edges):
            hitting = [a for a in graph if all(a & b for b in graph)]
            assert len(hitting) <= n-1
            if all(not a & b for a, b in combinations(graph, 2)):
                assert len(hitting) <= 1
            tests += 1
    print(tests, "marked graphs")
    # Every marking of every available matching after fixing one split side.
    R, S, _, lines = affine(2)
    for i in R:
        total = worst = 0
        for X in subsets(R-{i}):
            edges = [e-{i} for e in lines if i in e and not X & e]
            total += len(edges)
            worst += max(sum(all(a & b for b in g) for a in g) for g in subsets(edges))
        assert total == len(S) * 2**(len(R)-3)
        assert worst <= 2**(len(R)-1)
    print("per endpoint worst", worst, "among", total, "samples")


if __name__ == "__main__":
    for n in range(1, 5):
        R, S, _, lines = affine(n)
        print(len(R), "points,", len(S), "directions,", len(lines), "triples")
    projections()
    residual()
