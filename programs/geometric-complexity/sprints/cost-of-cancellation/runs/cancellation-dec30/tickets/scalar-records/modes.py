"""Finite checks of mixed readings in one stage of pairs.md."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product


def rank(rows):
    basis = {}
    for row in rows:
        r = list(map(Fraction, row))
        for i in sorted(basis):
            if r[i]:
                r = [a-r[i]*b for a, b in zip(r, basis[i], strict=True)]
        if any(r):
            j = next(i for i, a in enumerate(r) if a)
            basis[j] = [a/r[j] for a in r]
    return len(basis)


def stage(side):
    # Each of the two flags uses two disjoint groups. Labels are reused
    # across flags, and the banks have disjoint buckets.
    banks = [[{v + offset for v in group} for group in side] for offset in (0, 8)]
    groups = banks[0] + banks[1]
    edges = list(combinations(range(16), 2))

    def bilinear(a, b):
        return [int(i in a and j in b) + int(j in a and i in b) for i, j in edges]

    products = [bilinear(a, b) for a, b in combinations_with_replacement(groups, 2)]
    readings = []
    tests = 0
    for left, right in product((0, 2), repeat=2):
        a, b = [banks[0][left+i] | banks[1][right+i] for i in range(2)]
        assert not (a & b)
        rows = [[v//2 for v in bilinear(g, g)] for g in (a, b)] + [bilinear(a, b)]
        readings.extend(rows)
        for x, y in product(range(2), repeat=2):
            word = [x if v in a else y if v in b else 0 for v in range(16)]
            for (i, j), (u, v, w) in zip(edges, zip(*rows), strict=True):
                assert word[i]*word[j] == u*x + v*y + w*x*y
                tests += 1
    return rank(products), rank(readings), tests


if __name__ == "__main__":
    good = stage([[0, 1, 2], [3, 4, 5], [0, 3, 6], [1, 4, 7]])
    same_union = stage([[0, 1, 2], [3, 4, 5], [0, 3, 4], [1, 2, 5]])
    assert good[:2] == (36, 12)
    assert same_union[0] < 36 and same_union[1] < 12
    print("product rank, reading rank, tests", good, same_union)
