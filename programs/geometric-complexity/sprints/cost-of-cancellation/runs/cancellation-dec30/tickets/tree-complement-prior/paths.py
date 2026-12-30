"""Exact tests of the edge allocation lift. Only Python's standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial


def winners(points, price):
    scores = {p: sum(a * b for a, b in zip(p, price)) for p in points}
    best = max(scores.values())
    return {p for p, s in scores.items() if s == best}


def frames(n):
    """All rooted trees, with potentials obtained by following actual paths."""
    edges = tuple(combinations(range(n), 2))
    ids = range(len(edges))
    trees = {}
    for tree in combinations(ids, n - 1):
        paths = {0: [0] * len(edges)}
        for _ in range(n - 1):
            for i in tree:
                u, v = edges[i]
                if (u in paths) == (v in paths):
                    continue
                if u not in paths:
                    u, v = v, u
                paths[v] = paths[u].copy()
                paths[v][i] = 1 if u < v else -1
        if len(paths) == n:
            trees[frozenset(tree)] = [list(z) for z in zip(*(paths[v] for v in range(n)))]
    assert len(trees) == n ** (n - 2)
    return edges, trees


def path_matrix(n, edges, z):
    # Keep column 0 at zero. Explicitly check A Z = I in the other columns.
    for v, w in product(range(1, n), repeat=2):
        assert sum(((b == v) - (a == v)) * row[w]
                   for (a, b), row in zip(edges, z)) == (v == w)
    return [[row[b] - row[a] for a, b in edges] for row in z]


def scores(t, h):
    return tuple(1 + sum(row) - h[i][i] for i, row in enumerate(t))


def rows(ids, trees, matrices):
    # Rank by maximum intersection with a tree, independent of the tested order.
    for k in range(len(ids) + 1):
        for subset in combinations(ids, k):
            s = frozenset(subset)
            u = max(trees, key=lambda tree: len(s & tree))
            forest = s & u
            rank = len(forest)
            if rank == len(u):
                assert forest == u
            pairs = [(f, e, matrices[u][e][f] if e in forest else 0)
                     for f in set(ids) - s for e in s]
            yield s, rank, pairs


def inspect(ids, tests, t, h):
    assert all(t[i][i] == 0 for i in ids)
    assert sum(h[i][i] for i in ids) == tests[-1][1]
    for i, j in permutations(ids, 2):
        assert t[i][j] + t[j][i] == 1
        assert abs(h[i][j]) <= t[i][j]
    q = scores(t, h)
    negative = False
    for s, r, pairs in tests:
        k = len(s)
        gap = k * (2 * len(ids) + 1 - k) // 2 - r - sum(q[e] for e in s)
        terms = [t[f][e] - h[f][e] * d for f, e, d in pairs]
        assert all(x >= 0 for x in terms)
        assert sum(terms) == gap
        if gap == 0:
            assert all(t[f][e] == 0 for f, e, d in pairs if d == 0)
        negative |= any(h[f][e] * d < 0 for f, e, d in pairs)
    return q, negative


def ordering(order):
    return [[int(order.index(i) < order.index(j)) for j in range(len(order))]
            for i in range(len(order))]


def exhaustive(n):
    edges, trees = frames(n)
    m = len(edges)
    ids = range(m)
    matrices = {b: path_matrix(n, edges, z) for b, z in trees.items()}
    tests = list(rows(ids, trees, matrices))
    vectors = {b: tuple(int(e in b) for e in ids) for b in trees}
    all_q = Counter()
    r_vertices = set()
    sign_cases = 0
    for order in permutations(ids):
        rho = tuple(m - order.index(i) for i in ids)
        r_vertices.add(rho)
        best = winners(vectors.values(), rho)
        assert len(best) == 1
        tree = frozenset(i for i, a in enumerate(next(iter(best))) if a)
        q, negative = inspect(ids, tests, ordering(order), matrices[tree])
        sign_cases += negative
        assert tuple(q[i] + vectors[tree][i] for i in ids) == rho
        all_q[q] += 1
    assert max(all_q.values()) <= 2 ** (n - 2)
    assert sum(all_q.values()) == factorial(m)
    if n == 4:
        assert sign_cases > 0
        # A cyclic orientation on the last three edges cannot be a mixture
        # of orders. Its projection must still pass all the inequalities.
        tree = frozenset(range(3))
        t = ordering(tuple(ids))
        t[3][5], t[5][3] = 0, 1
        inspect(ids, tests, t, matrices[tree])
    if n == 3:
        # The missing sign allows a non-greedy basis and a false point.
        h = matrices[frozenset((0, 1))]
        t = ordering((1, 2, 0))
        assert all(t[i][j] >= h[i][j] for i, j in permutations(ids, 2))
        assert scores(t, h) == (0, 2, 2)
        assert h[0][2] == -1 and t[0][2] == 0
    # Maxima of vertex sets suffice here since the sorted order refines
    # both fans. Compare whole convex hulls via all sums and decompositions.
    ties = 0
    for w in product(range(-1, 2), repeat=m):
        pp = winners(vectors.values(), w)
        qq = winners(all_q, w)
        rr = winners(r_vertices, w)
        sums = {tuple(a + b for a, b in zip(p, q)) for p in pp for q in qq}
        assert rr <= sums
        best = sum(a * b for a, b in zip(w, next(iter(rr))))
        assert all(sum(a * b for a, b in zip(w, y)) == best for y in sums)
        # All sums are in R by the exhaustive subset tests.
        ties += len(rr) > 1
    print(f"K{n}: {len(all_q)} vertices, {len(tests)*factorial(m)} rows, "
          f"{sign_cases} orders with a negative product, {ties}/{3**m} ties")


def fractional():
    n = 5
    edges, trees = frames(n)
    ids = range(len(edges))
    matrices = {b: path_matrix(n, edges, z) for b, z in trees.items()}
    tests = list(rows(ids, trees, matrices))
    # Center plus an oriented triangle circulation times one potential.
    # Varying the circulation leaves its incidence divergence zero.
    z = [[Fraction((b == v) - (a == v) - (b == 0) + (a == 0), n)
          for v in range(n)] for a, b in edges]
    for e, sign in [((0, 1), -1), ((1, 2), -1), ((0, 2), 1)]:
        z[edges.index(e)][1] += Fraction(sign, 2)
    h = path_matrix(n, edges, z)
    assert h[0][0] == Fraction(-1, 10)
    t = [[0] * len(ids) for _ in ids]
    for i, j in combinations(ids, 2):
        t[i][j] = abs(h[i][j])
        t[j][i] = 1 - t[i][j]
    inspect(ids, tests, t, h)
    print(f"K5: {len(tests)} fractional rows, diagonal {h[0][0]}")


if __name__ == "__main__":
    exhaustive(3)
    exhaustive(4)
    fractional()
