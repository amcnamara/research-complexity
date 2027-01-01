"""Finite checks using all tight atoms, with exact integer comparisons."""
from collections import Counter
from itertools import combinations, product
from math import comb


def coords(m):
    return list(combinations(range(m), 2))


def rank(rows):
    # Integer elimination, no numerical threshold.
    pivots = {}
    for row in rows:
        for j in sorted(pivots):
            if row[j]:
                p = pivots[j]
                row = [p[j]*x - row[j]*y for x, y in zip(row, p)]
        j = next((i for i, x in enumerate(row) if x), None)
        if j is not None:
            pivots[j] = row
    return len(pivots)


def signatures(blocks, flips):
    """Linear coefficients of each signed-pair entry on the tight simplex."""
    m = len(blocks)
    edges = coords(m)
    columns = [[] for _ in edges]
    for t in combinations(product(range(m), (-1, 1)), 3):
        labelled = [(blocks[i], s*flips[i]) for i, s in t]
        if not any(a == b and s != z for (a, s), (b, z) in combinations(labelled, 2)):
            continue
        for k, (i, j) in enumerate(edges):
            columns[k].append(sum(s*z for (u, s), (v, z) in combinations(t, 2)
                                  if u == i and v == j))
    return columns


def signed_face(blocks, flips):
    cols = signatures(blocks, flips)
    m, r = len(blocks), len(set(blocks))
    assert rank(cols) == comb(m, 2) - comb(r, 2)
    classes = Counter()
    free = 0
    for c in cols:
        lead = next((x for x in c if x), 0)
        if not lead:
            free += 1
        else:
            classes[tuple(lead*x for x in c)] += 1
    # Maximizing permutations can exchange positions in every absolute tie.
    return free + sum(v-1 for v in classes.values())


def check_partitions(m):
    count = 0
    for t in range(m//2 + 1):
        blocks = [i//2 if i < 2*t else i for i in range(m)]
        for orientations in product((-1, 1), repeat=t):
            flips = [orientations[i//2] if i < 2*t and i%2 else 1 for i in range(m)]
            d = signed_face(blocks, flips)
            assert d == comb(m-t, 2) - comb(t, 2)
            count += 1
    for orientations in product((-1, 1), repeat=2):
        d = signed_face([0, 0, 0] + list(range(3, m)), [1, *orientations] + [1]*(m-3))
        assert d == comb(m-2, 2) - (m-3)
        count += 1
    if m % 3 == 0:
        assert signed_face([i//3 for i in range(m)], [1]*m) == 0
        count += 1
    return count


def check_banks(m):
    edges = coords(m)
    count = 0
    for a in range(1, m-1):
        for b in range(1, m-a):
            for c in range(1, m-a-b+1):
                k = a+b+c
                banks = [range(a), range(a, a+b), range(a+b, k)]
                triangles = list(product(*banks))
                rows = [[1] + [int(i in tri and j in tri) for i, j in edges]
                        for tri in triangles]
                area = a*b + a*c + b*c
                assert rank(rows) == area - k + 1
                covers = [set(x) | set(y) for x, y in combinations(banks, 2)]
                remaining = {e for e in edges if all(set(e) & s for s in covers)}
                assert remaining == {e for tri in triangles for e in combinations(tri, 2)}
                assert len(remaining) == area
                count += 1
    return count


if __name__ == "__main__":
    for n in range(5, 10):
        print(n, check_partitions(n), check_banks(n))
