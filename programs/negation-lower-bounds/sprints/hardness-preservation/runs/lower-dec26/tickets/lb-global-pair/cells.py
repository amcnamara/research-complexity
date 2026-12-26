"""Check fixed counts, marked endpoints and relabelling at small orders."""
from collections import Counter
from itertools import combinations, permutations, product


def graphs(n):
    vs = range(n)
    pairs = list(combinations(vs, 2))
    for mask in range(1 << len(pairs)):
        graph = {(x, y) for i, pair in enumerate(pairs) if mask >> i & 1
                 for x, y in (pair, pair[::-1])}
        yield graph


def counts(n, A, B):
    vs = range(n)
    d = (len(B)-len(A))//2
    colors = [[0]*n, [0]*n]
    m = min(max(Counter(sum(i == x for i, _ in G) for x in vs).values())
            for G in (A, B))
    for step in range(n):
        groups = range(max(colors[0])+1)
        features = [[], []]
        for X, (G, cols) in enumerate(zip((A, B), colors)):
            for i, j, k in product(groups, groups, range(1, n)):
                hit = {x for x in vs if cols[x] == i and
                       sum(cols[y] == j and (x, y) in G for y in vs) >= k}
                features[X].append(hit)
        diff = [len(b)-len(a) for a, b in zip(*features)]
        assert sum(diff) == 2*d
        if min(diff) < 0:
            return 0, 0, 0
        assert sum(a > 0 for a in diff) <= 2*d
        profiles = [[], []]
        for X in (0, 1):
            for x in vs:
                profile = []
                for h, g in zip(features[X], diff):
                    if g == 0:
                        assert (x not in h) == (len(h - {x}) >= len(h))
                        profile.append(x in h)
                profiles[X].append((colors[X][x], tuple(profile)))
        if Counter(profiles[0]) != Counter(profiles[1]):
            return 0, 0, 0
        labels = {a: i for i, a in enumerate(sorted(set(profiles[0])))}
        colors = [[labels[a] for a in row] for row in profiles]
        if step == 0:
            uncertain = {a for k, x in enumerate(diff, 1) if x for a in (k-1, k)}
            for G in (A, B):
                assert sum(sum(i == x for i, _ in G) in uncertain
                           for x in vs) <= 4*d*m
        if len(labels) == len(groups):
            break
    def edge_cells(graph, cols):
        return Counter(tuple(sorted((cols[x], cols[y]))) for x, y in graph if x < y)
    left, right = [edge_cells(g, c) for g, c in zip((A, B), colors)]
    if left - right:
        return 0, 0, 0
    hidden = right - left
    assert sum(hidden.values()) == d
    affected = {i for label in hidden for i in label}
    assert sum(i in affected for i in colors[0]) <= 4*d*m
    for G, cols in zip((A, B), colors):
        for x, y in combinations(vs, 2):
            cell = tuple(sorted((cols[x], cols[y])))
            if cell not in hidden:
                count = sum(tuple(sorted((cols[i], cols[j]))) == cell
                            for i, j in G if i < j and (i, j) != (x, y))
                assert (count >= left[cell]) == ((x, y) not in G)
    return 1, int(bool(hidden)), step


def marks(n):
    vs = range(n)
    pairs = list(combinations(vs, 2))
    source = set(range((n+1)//2))
    tested = 0
    for mask in graphs(n):
        marked = {i for i, j in mask if {i, j} <= source}
        for pi in permutations(vs):
            target = {pi[i] for i in marked}
            for i, j in pairs:
                if {i, j} <= source and (i, j) in mask:
                    assert {pi[i], pi[j]} <= target
            tested += 1
    return tested


if __name__ == "__main__":
    cases = [counts(n, a, b) for n in range(2, 5) for a, b in product(graphs(n), repeat=2)
             if len(a) <= len(b)]
    print("ordered graph pairs, surviving, positive surplus, max last step:",
          len(cases), sum(c[0] for c in cases), sum(c[1] for c in cases), max(c[2] for c in cases))
    print("mask transports:", sum(marks(n) for n in range(2, 6)))
