"""Exact checks for (11), (12) and the limitation after (16)."""

from fractions import Fraction as F

from checks import dot, minus, support, unit


def rank(rows):
    pivots = {}
    for row in rows:
        current = tuple(map(F, row))
        for i in range(len(current)):
            if not current[i]:
                continue
            if i not in pivots:
                pivots[i] = tuple(t / current[i] for t in current)
                break
            current = minus(current, pivots[i], current[i])
    return len(pivots)


def total(vectors):
    return tuple(map(sum, zip(*vectors, strict=True)))


def check_pair():
    # C_2 in coordinates (x1-x12,x2-x12,x12) is a simplex.
    c = [(0,) * 3] + [unit(3, j) for j in range(3)]
    v = (1, 1, -1)
    cols = [(j, t) for j in range(4) for t in (0, 1)]
    y = [tuple(t * z for z in v) for _, t in cols]
    x = [minus(c[j], v, -t) for j, t in cols]
    # Each facet of the sum comes from a simplex facet or from a normal
    # zero on the segment. Enumerate primitive coefficients in each cone.
    normals = [(1, 1, 1)] + [minus(c[0], e) for e in c[1:]]
    coef = [unit(4, j) for j in range(4)]
    coef += [minus(unit(4, i), unit(4, j), -1)
             for i in range(4) for j in range(i)
             if dot(normals[i], v) * dot(normals[j], v) < 0]
    prices = [tuple(dot(h, z) for z in zip(*normals, strict=True)) for h in coef]
    assert len(prices) == 8
    for w in prices:
        face = [p for p in x if dot(p, w) == support(x, w)]
        assert rank([minus(p, face[0]) for p in face]) == 2
    assert all(rank([w for w in prices if dot(p, w) == support(x, w)]) == 3 for p in x)

    simplex = [tuple(h[i] * int(i == j) for h in coef for j, _ in cols)
               for i in range(4)]
    segment = [tuple(max(s * dot(w, v), 0) * int(t == (1-s)//2)
                     for w in prices for _, t in cols) for s in (1, -1)]
    slack = lambda pts: tuple(support(pts, w) - dot(p, w) for w in prices for p in pts)
    assert total(segment) == slack(y)
    assert total(segment + simplex) == slack(x)
    assert total(simplex) == slack([c[j] for j, _ in cols])
    assert rank(segment) == 2 and rank(segment + simplex) == 6

    zero = (0,) * (len(cols) * len(prices))
    atoms = [s + zero for s in segment] + [zero + s for s in segment + simplex]
    affine = [tuple(int(w == u) for w in prices for _ in cols) for u in prices]
    affine += [tuple(w[d] * int(col == k) for w in prices for col in cols)
               for k in cols for d in range(3)]
    diagonal = [a + a for a in affine]
    loss = len(atoms) + rank(diagonal) - rank(atoms + diagonal)
    assert loss == 1
    assert total(atoms[:4]) == total(segment) * 2
    assert rank([total(atoms[:4])] + diagonal) == rank(diagonal)
    assert total(atoms[4:]) == zero + total(simplex)
    print(f"8 matched columns, 8 facets, separate ranks 2 and 6, nullity {loss}, 4 rows removed")


def spike():
    s = 8
    d = F(1, 1 << s)
    checked = 0
    for a in range(1 << s):
        if a.bit_count() != s // 4:
            continue
        for b in range(1 << s):
            hits = (a & b).bit_count()
            if hits > 1:
                continue
            # Only the b-th slot is populated in this column.
            amount = (1 << s) * (1 - hits)**2
            assert d * amount == 1 - hits
            if not hits:
                assert amount.bit_length() - 1 == s
            checked += 1
    assert (1 << s) * d == 1
    assert F(1, 12) < F(91, 8 * 129)
    print(f"rank-one projection, weight 1, {checked} exact entries, log2 spike {s}")


if __name__ == "__main__":
    check_pair()
    spike()
