"""Small exact controls for hidden products and order counting."""
from itertools import combinations, permutations
from math import comb, isqrt


def trade(u, f, v, t):
    assert len({u, f, v, t}) == 4
    return {tuple(sorted((x, y))) for x in (u, f) for y in (v, t)}


def cycle_counts():
    # Every simple graph on six labels. Precompute all prescribed trade masks.
    k = 6
    edges = list(combinations(range(k), 2))
    checks = [sum(1 << edges.index(e) for e in trade(*p))
              for p in permutations(range(k), 4)]
    for bits in range(1 << len(edges)):
        adj = [0] * k
        for j, (u, v) in enumerate(edges):
            if bits >> j & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        codegrees = [(a & b).bit_count() for a in adj for b in adj]
        walks = sum(t**2 for t in codegrees)
        assert walks * k**4 >= (2 * bits.bit_count())**4
        distinct = sum((bits & mask) == mask for mask in checks)
        assert distinct == sum(t * (t-1) for t in codegrees) - sum(
            a.bit_count() * (a.bit_count()-1) for a in adj)
        assert 0 <= walks - distinct <= 6*k**3
    return 1 << len(edges)


def bipartite():
    # Two lists in the same part order. Crossing the indices is essential.
    cases = 0
    for a in range(4, 9):
        for b in range(4, 9):
            vertices = range(a + b)
            hidden = {(i, j) for i in range(a) for j in range(a, a+b)}
            count = sum(trade(*x) <= hidden for x in permutations(vertices, 4))
            assert count == 2*a*(a-1)*b*(b-1)
            left = [(0, 1), (a, a+1)]
            right = [(2, 3), (a+2, a+3)]
            for i in range(2):
                for j in range(2):
                    assert (trade(*left[i], *right[j]) <= hidden) == (i != j)
            cases += 1
    return cases


def anchors():
    # A separate block for each permitted set of labels, all used together.
    cases = 0
    for r in (16, 32):
        k, m = r*3, r//4
        groups = [set(range(5*i, 5*i+5)) for i in range(m)]
        union = set()
        for n in range(1 + r//16):
            for anchors in combinations(range(k), n):
                union.update(anchors)
                remain = [sorted(g) for g in groups if g.isdisjoint(anchors)]
                assert len(remain) >= m - r//16
                for u, v, marker, f, t in remain:
                    for literal in (u, v):
                        assert all(set(e).isdisjoint(anchors)
                                   for e in trade(literal, f, marker, t))
                for g, h in combinations(remain, 2):
                    for i in (0, 2):  # product, constant
                        assert all(set(e).isdisjoint(anchors)
                                   for e in trade(g[i], g[3], h[i], h[3]))
                cases += 1
        assert union == set(range(k))
    return cases


def best_order(m):
    # Maximize the disjoint-pair count over all permutations.
    # A tie can only remove strictly won pairs. For a given prefix set,
    # appending a column only needs to know if a competitor is already there.
    n = 1 << m
    competitors = [sum(1 << z for z in range(n) if (x & z).bit_count() == 1)
                   for x in range(n)]
    test = [[competitors[x] for x in range(n) if x & y == 0] for y in range(n)]
    opt = [0] * (1 << n)
    for mask in range(1, len(opt)):
        tail = mask
        while tail:
            bit = tail & -tail
            prefix = mask ^ bit
            y = bit.bit_length() - 1
            score = sum((row & prefix) == 0 for row in test[y])
            opt[mask] = max(opt[mask], opt[prefix] + score)
            tail -= bit
    assert opt[-1] <= isqrt(9 * 2**(3*m))
    return opt[-1]


if __name__ == "__main__":
    print("six-label graphs", cycle_counts())
    print("complete bipartite cases", bipartite())
    print("anchor sets", anchors())
    print("maximum ordered coverage", [best_order(m) for m in range(5)])
