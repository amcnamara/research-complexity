"""Check the restricted affine dimensions using rooted path matrices."""
from itertools import combinations, permutations
from math import comb, gcd

from paths import frames, path_matrix


def exact_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            col = next((i for i, x in enumerate(row) if x), None)
            if col is None:
                break
            if col not in pivots:
                pivots[col] = row
                break
            other = pivots[col]
            row = [other[col] * a - row[col] * b for a, b in zip(row, other)]
            divisor = gcd(*row) or 1
            row = [a // divisor for a in row]
    return len(pivots)


def verify(n):
    # Vertex n-1 is the omitted vertex d. The root is 0.
    d = n - 1
    edges, trees = frames(d)
    nonroot = [i for i, (u, _) in enumerate(edges) if u]
    projected = []
    for t, z in trees.items():
        h = path_matrix(d, edges, z)
        assert all(h[f][e] == (e == f) for f in range(len(edges)) for e in t)
        projected.append([z[f][v] for f in nonroot for v in range(1, d)])
    assert [0] * len(projected[0]) in projected
    assert exact_rank(projected) == (n - 2) * comb(n - 2, 2)

    # Check both tight-prefix completions directly, indexing in K_n.
    full, completions = frames(n)
    spokes = frozenset(i for i, edge in enumerate(full) if d in edge)
    star = path_matrix(n, full, completions[spokes])
    prefixes = 0
    for tree in trees:
        t = frozenset(full.index(edges[e]) for e in tree)
        for f in spokes:
            a = path_matrix(n, full, completions[t | {f}])
            assert all(a[e][f] == 0 for e in t)
        for f in set(range(len(full))) - spokes - t:
            assert all(star[e][f] == 0 for e in t)
        prefixes += 2
    print(f"K{n}: {prefixes} prefixes, potential dimension {exact_rank(projected)}")


def pairs():
    # The order of a tail of size six already spans all 15 pair coordinates.
    tail = range(6)
    vectors = [[int(p.index(i) > p.index(j)) for i, j in combinations(tail, 2)]
               for p in permutations(tail)]
    assert exact_rank(vectors) == comb(len(tail), 2)
    print(f"{len(vectors)} tail orders, pair dimension {exact_rank(vectors)}")


if __name__ == "__main__":
    for size in range(4, 7):
        verify(size)
    pairs()
