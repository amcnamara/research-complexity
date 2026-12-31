"""Small exact checks for adaptive.md. Run with python3 -B adaptive.py."""
from fractions import Fraction as F
from itertools import combinations, product

from deletion import rank


def weighted_rectangles(d):
    """For every choice of rows keep every column that avoids single hits."""
    masks = range(1 << d)
    kill = [sum(1 << a for a in masks if (a & b).bit_count() == 1) for b in masks]
    disj = [sum(1 << a for a in masks if not a & b) for b in masks]
    for rows in range(1 << len(masks)):
        weight = sum((disj[b] & rows).bit_count() << b.bit_count()
                     for b in masks if not kill[b] & rows)
        assert weight <= 3**d
    return 1 << len(masks)


def mutual(cells, d):
    masks = range(1 << d)
    cols = [{b for a, b in cells if a == i} for i in masks]
    hits = [{j for j in masks if any((j & b).bit_count() == 1 for b in cols[i])}
            for i in masks]
    M = [[sum(1 << b.bit_count() for b in cols[i] & cols[j]) for j in masks]
         for i in masks]
    W = sum(map(sum, M))
    assert (F(3, 2)**d)*W >= len(cells)**2
    charges = [sum(M[i][j] for j in masks if j not in hits[i]) for i in masks]
    for i in masks:
        k = i.bit_count()
        assert charges[i] <= 2**k * 3**(d-k)
    if not any(j in hits[i] and i in hits[j] for i, j in combinations(masks, 2)):
        assert W <= 2*sum(charges) <= 2*5**d
    else:
        i, j = next((i, j) for i, j in combinations(masks, 2)
                    if j in hits[i] and i in hits[j])
        # Vary all five directions independently in the two-mask restriction.
        for signs in product((0, 1), repeat=5):
            first, last = (i, j) if sum(signs) >= 3 else (j, i)
            assert any((first & b).bit_count() == 1 for b in cols[last])
    return not any(j in hits[i] and i in hits[j] for i, j in combinations(masks, 2))


def mark_tables():
    d = 2
    masks = range(1 << d)
    disj = [(a, b) for a in masks for b in masks if not a & b]
    hits = sum(mutual({c for c, on in zip(disj, use) if on}, d)
               for use in product((0, 1), repeat=len(disj)))
    print(2**len(disj), "mark tables tested,", hits, "without mutual pairs")


def payment(a, v, d=3, m=3):
    """A simplex at each word, plus a varying old loss and tiny split."""
    cell = [(x, j) for x in [0] + [1 << i for i in range(d)]
            for j in range(-1, m)]
    cell += [(x, -1) for x in range(1 << d) if x.bit_count() == 2]
    n = len(cell)
    scale = n**5
    tiny = F(1, scale**3)
    raw, normalized = [], []
    for step in range(m):
        w = [3**(step-j) if j <= step else 0 for j in range(m)]
        old = (1+scale)**3 * (step+1)
        pays = [F(old)]
        for x, y in cell:
            t = (a & x).bit_count() - (v & x).bit_count()
            h = sum(w)*t*(t+1)//2 - (w[y] if y >= 0 else 0)*t
            assert h >= 0
            pays.extend(F(scale*h, n)*q for q in (tiny, 1-tiny))
        for i, j in product(range(d), range(m)):
            l = 1 << i
            read = [0]
            for x, y in cell:
                sign = ((x == l)-(x == 0))*((y == j)-(y == -1))
                read.extend([n*sign]*2)
            expected = -scale*w[j]*(int(bool(a & l))-int(bool(v & l)))
            assert sum(c*z for c, z in zip(read, pays)) == expected
            assert abs(sum(c*z for c, z in zip(read, pays) if z >= 1)-expected) \
                < F(scale, 4)
        raw.append(pays)
        normalized.append([z / sum(pays) for z in pays])
    assert rank(raw) == rank(normalized) == m
    # Test every possible single position deletion in this example.
    for k in range(len(raw[0])):
        assert rank([r[:k]+r[k+1:] for r in normalized]) == m
    return d*m*m, len(raw[0])


if __name__ == "__main__":
    print(sum(weighted_rectangles(d) for d in range(5)), "weighted rectangles")
    mark_tables()
    totals = [payment(a, v) for a, v in product(range(8), repeat=2) if a != v]
    print(sum(t for t, _ in totals), "mixed readings,", sum(k for _, k in totals),
          "single deletions")
