"""Boundary-class counting checks, no search algorithms or sampling.

Enumerate small regular graphs' edge subsets. Group by parity vector and
verify each conditional mean, including isolated pairs and pruned surplus.
"""
from collections import Counter, defaultdict
from itertools import combinations, product


def regular(name, n, edges):
    m = len(edges)
    assert m == 2*n
    star = [sum(1 << k for k, edge in enumerate(edges) if v in edge)
            for v in range(n)]
    assert all(mask.bit_count() == 4 for mask in star)
    classes = defaultdict(Counter)
    for mask in range(1 << m):
        incident = [mask & s for s in star]
        parity = tuple(value.bit_count() % 2 for value in incident)
        isolated = incident.count(0)
        pairs = sum(incident[u] == incident[v] == (1 << i)
                    for i, (u, v) in enumerate(edges))
        excess = mask.bit_count() - pairs - (n - isolated - 2*pairs)
        assert excess == mask.bit_count() - n + isolated + pairs
        classes[parity].update(assignments=1, edges=mask.bit_count(),
                               isolated=isolated, pairs=pairs, excess=excess)
    assert len(classes) == 1 << (n-1)
    for parity, stats in classes.items():
        total = stats["assignments"]
        even = parity.count(0)
        both_odd = sum(parity[u] and parity[v] for u, v in edges)
        assert total == 1 << (m-n+1)
        assert stats["edges"] == n*total
        assert 8*stats["isolated"] == even*total
        assert 32*stats["pairs"] == both_odd*total
        assert 16*stats["excess"] >= n*total
    print(name, "assignments", 1 << m, "classes", len(classes))


def block():
    """Every internal assignment on K5 minus an edge with two terminal bits."""
    edges = list(combinations(range(5), 2))
    edges.remove((0, 1))
    tested = passed = 0
    for x, y in product(range(2), repeat=2):
        counts = Counter()
        for mask in range(1 << len(edges)):
            parities = [x, y, 0, 0, 0]
            for i, (u, v) in enumerate(edges):
                if mask & (1 << i):
                    parities[u] ^= 1
                    parities[v] ^= 1
            counts[tuple(parities)] += 1
            tested += 1
            if all(parities):
                assert x != y
                passed += 1
        assert len(counts) == 16 and set(counts.values()) == {32}
        assert all(sum(p) % 2 == (x ^ y) for p in counts)
    print("two-link block", tested, "all-one matches", passed)


if __name__ == "__main__":
    regular("K5", 5, list(combinations(range(5), 2)))
    regular("octahedron", 6, [(u, v) for u, v in combinations(range(6), 2)
                               if u//2 != v//2])
    regular("K4,4", 8, list(product(range(4), range(4, 8))))
    block()
