"""Exact facet and paired slack checks on C_3 plus a tetrahedron."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def sub(x, y, c=1):
    return tuple(a - c * b for a, b in zip(x, y, strict=True))


def eliminate(rows):
    """Reduced row basis over Q, indexed by pivot positions."""
    pivots = {}
    for w in rows:
        row = tuple(map(F, w))
        for j, v in pivots.items():
            if row[j]:
                row = sub(row, v, row[j])
        i = next((j for j, a in enumerate(row) if a), None)
        if i is not None:
            normalized = tuple(a / row[i] for a in row)
            for j, v in pivots.items():
                if v[i]:
                    pivots[j] = sub(v, normalized, v[i])
            pivots[i] = normalized
    return pivots


def kernel(rows, width):
    pivots = eliminate(rows)
    for j in range(width):
        if j not in pivots:
            yield tuple(-pivots[i][j] if i in pivots else int(i == j) for i in range(width))


def support(points, w):
    return max(dot(x, w) for x in points)


def gaps(points, w):
    return tuple(support(points, w) - dot(x, w) for x in points)


def candidate_normals(c, p):
    # A facet of the sum has five independent differences of winning
    # vertices from the two factors. Use both orientations of its normal.
    for k in range(1, 5):
        for z in combinations(p, k):
            for x in combinations(c, 7 - k):
                diffs = [sub(a, seq[0]) for seq in (z, x) for a in seq[1:]]
                normals = list(kernel(diffs, 6))
                if len(normals) != 1:
                    continue
                v = normals[0]
                scale = lcm(*(a.denominator for a in v))
                for sign in (-1, 1):
                    w = tuple(int(a * scale * sign) for a in v)
                    if dot(w, x[0]) == support(c, w) and dot(w, z[0]) == support(p, w):
                        assert gcd(*w) == 1
                        yield w


def joint_kernel(prices, table):
    # At each matched column impose equality of changes. Then the common
    # column minus the reference column must belong to the image of W.
    relations = list(kernel(zip(*prices, strict=True), len(prices)))
    assert len(relations) == len(prices) - 6
    constraints = []
    for col in table:
        for neg, pos in col:
            constraints.append(neg + tuple(-a for a in pos))
        for r in relations:
            a = [sub(row[0], ref[0]) for row, ref in zip(col, table[0], strict=True)]
            constraints.append(tuple(dot(r, v) for v in zip(*a, strict=True))
                               + (0,) * len(col[0][1]))
    return list(kernel(constraints, len(constraints[0])))


def atom(a, i):
    return tuple(x * (i == j) for j, x in enumerate(a))


def check():
    c = [(i, j, k, i*j, i*k, j*k) for i, j, k in product(range(2), repeat=3)]
    p = [(0, 0, 0, 1, 0, 0), (0,) * 6, (0,) * 4 + (1, 0), (0,) * 5 + (1,)]
    cols = list(product(range(len(c)), range(len(p))))
    x = [sub(c[i], p[j], -1) for i, j in cols]
    prices = sorted(set(candidate_normals(c, p)))
    for w in prices:
        face = [v for v in x if dot(v, w) == support(x, w)]
        assert len(eliminate(sub(v, face[0]) for v in face)) == 5
    for v in x:
        assert len(eliminate(w for w in prices if dot(w, v) == support(x, w))) == 6

    def rows(i, j, split, tilt):
        for w in prices:
            a, b = gaps(c, w), gaps(p, w)
            neg = atom(b, j)
            if split:
                # Dual freedom on the base is a transfer between beta and gamma.
                shift = min(b[1:]) * tilt
                alpha = atom([h + b[0] for h in a], i if j == 0 else -1)
                beta = atom([h + shift for h in a], i if j else -1)
                gamma = atom([h - shift for h in b[1:]], j - 1)
                pos = alpha + beta + gamma
            else:
                pos = atom(a, i) + neg
            assert min(neg + pos) >= 0 and sum(pos) - sum(neg) == a[i]
            yield neg, pos

    print(f"{len(cols)} matched vertices and {len(prices)} facets")
    for split, tilt in ((False, 0), (True, 0), (True, F(1, 2)), (True, 1)):
        table = [list(rows(i, j, split, tilt)) for i, j in cols]
        products = list(zip(*(a + b for col in table for a, b in col), strict=True))
        assert all(any(v) for v in products)
        directions = joint_kernel(prices, table)
        if split:
            assert not directions
        else:
            assert directions == [(1,) * 4 + (0,) * 8 + (1,) * 4]
        print(f"split={split}, base tilt={tilt}, slots={len(products)}, "
              f"kernel dimension={len(directions)}, maximum zeros={8*len(directions)}")


if __name__ == "__main__":
    check()
