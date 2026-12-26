"""Finite checks of the two graph pins at the first graph-sensitive loss."""
from itertools import combinations
from math import comb, factorial


def check_graph_layer(w):
    edges = list(combinations(range(w), 2))
    q = len(edges)
    k = (w + 1) // 2
    b = w - 2 * (k - 1)
    a = k - 1 - b
    u = a + 3 * b
    count = factorial(w) // (2**a * 6**b * factorial(a) * factorial(b))
    # A missing-edge set must hit every possible clique.
    cliques = list(combinations(range(w), k))
    hit = [sum(1 << j for j, c in enumerate(cliques) if x in c and y in c)
           for x, y in edges]
    all_hit = (1 << len(cliques)) - 1
    pair = [[0] * q for _ in range(q)]
    total = 0
    for s in (u - 1, u):
        for missing in combinations(range(q), s):
            seen = 0
            for i in missing:
                seen |= hit[i]
            if seen == all_hit:
                assert s == u
                total += 1
                for i, j in combinations(missing, 2):
                    pair[i][j] += 1
    assert total == count
    for i, j in combinations(range(q), 2):
        if set(edges[i]) & set(edges[j]):
            assert pair[i][j] * w * comb(w - 1, 2) == total * 3 * b
        else:
            assert pair[i][j] * 3 * comb(w, 4) == total * (comb(u, 2) - 3 * b)
    print("order, minimum, extremizers, named pairs", w, u, total, comb(q, 2))


def check_stars(w):
    edges = [frozenset(e) for e in combinations(range(w), 2)]
    q = len(edges)
    # A common third edge lies in exactly one of the two incident sets.
    adjacent = [sum(1 << g for g in range(q) if e & edges[g]) for e in edges]
    comparisons = []
    for i, j in combinations(range(q), 2):
        mask = (adjacent[i] ^ adjacent[j]) & ~((1 << i) | (1 << j))
        assert mask
        comparisons.append((mask, (1 << i) | (1 << j)))

    def separates(probes):
        for witnesses, both in comparisons:
            if not (witnesses & probes or probes & both == both):
                return False
        return True

    groups = w // 5
    centers = {i: min(i // 5, groups - 1) * 5 for i in range(w)}
    stars = sum(1 << j for j, e in enumerate(edges)
                if centers[min(e)] == centers[max(e)] == min(e))
    assert stars.bit_count() == w - groups and separates(stars)
    tested = 0
    if w <= 8:
        # Separation is increasing in the set of probes.
        for sub in combinations(range(q), w - groups - 1):
            assert not separates(sum(1 << i for i in sub))
            tested += 1
    print("order, star size, smaller sets checked", w, stars.bit_count(), tested)


if __name__ == "__main__":
    for w in range(5, 9):
        check_graph_layer(w)
    for w in [*range(5, 11), 14, 15, 16, 19, 23, 30]:
        check_stars(w)
    for w in range(16, 10001):
        b = w - 2 * ((w + 1) // 2 - 1)
        u = (w + 1) // 2 - 1 + 2 * b
        assert 4 * comb(u, 2) > 3 * b * (w + 1)
