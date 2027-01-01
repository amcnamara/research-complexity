"""Rank tests on two specified tables. No search for facets or optima."""

from itertools import combinations, product
from math import gcd


# Each row has right hand side 2. Label each graph with consecutive bits.
EDGE_POINT = (
    3,
    ((), (0,), (1,), (2,), (0, 2), (1, 2)),
    ((2, 2, 0), (0, 0, 2)),
)
PENTAGON = (
    5,
    ((), (0,), (1,), (2,), (3,), (4,), (0, 2), (1, 3), (2, 4), (0, 3), (1, 4)),
    ((2, 2, 0, 0, 0), (1, 1, 1, 1, 1)),
)


def rank(rows):
    """Integer row operations. The pivot order is the coordinate order."""
    basis = {}
    for row in rows:
        for col in range(len(row)):
            if not row[col]:
                continue
            if col not in basis:
                basis[col] = row
                break
            p = basis[col]
            row = [p[col] * x - row[col] * y for x, y in zip(row, p)]
            d = gcd(*row)
            if d > 1:
                row = [x // d for x in row]
    return len(basis)


def check(table, g, t, anchors):
    r, local, facets = table
    for row in facets:
        tight = [s for s in local if sum(row[v] for v in s) == 2]
        assert rank([[int(v in s) for v in range(r)] for s in tight]) == r
    active = [(i, s, ()) for i, s in product(range(g), local) if s]
    empty = [(None, (), a) for k in range(anchors + 1)
             for a in combinations(range(anchors), k)]
    words = list(product(active + empty, range(-1, t)))
    support = [
        frozenset([i * r + v for v in s] +
                  [g * r + t + l for l in a] +
                  ([g * r + j] if j >= 0 else []))
        for (i, s, a), j in words
    ]
    features = sorted({c for word in support for k in range(3)
                       for c in combinations(sorted(word), k)})
    matrix = [[int(set(c) <= word) for c in features] for word in support]
    assert rank(matrix) == len(features)
    seen = set()
    for menu in product(facets, repeat=g * t):
        tight = []
        for index, ((i, s, a), j) in enumerate(words):
            slack = 2 * int(len(a) == 2)
            if j >= 0:
                slack += 2 * (1 - len(a))
                if i is not None:
                    slack -= sum(menu[i * t + j][v] for v in s)
            assert slack >= 0
            if slack == 0:
                tight.append(index)
        assert tuple(tight) not in seen
        seen.add(tuple(tight))
        nullity = len(features) - rank(matrix[index] for index in tight)
        assert nullity == (1 if anchors == 2 else t)
    print(f"r={r} blocks={g} selectors={t} anchors={anchors} words={len(words)} "
          f"augmented_rank={len(features)} menus={len(seen)} codimension={nullity}")


if __name__ == "__main__":
    for case, blocks, selectors in [(EDGE_POINT, 2, 2), (PENTAGON, 1, 3)]:
        for count in range(3):
            check(case, blocks, selectors, count)
