"""Check separate nonnegative factors for the two-count Hamming cut with integers."""
from collections import Counter
from itertools import product


def truth(mask, i, j, m):
    return (mask >> (i*(m+1)+j)) & 1


def counts(x, m):
    return (x & ((1 << m)-1)).bit_count(), (x >> m).bit_count()


def half_labels(x, m, den, unit, row):
    """Labels for one half. In the unit test use enumeration on the tiny cube."""
    a = x.bit_count()
    if unit:
        for t in range(1 << m):
            if row:
                yield int(x == t)
            else:
                yield den*((t ^ x).bit_count() - (t.bit_count() != a))
        return
    assert den % m == 0
    for h in range(m):
        bit = (x >> h) & 1
        margin = m-a if bit else a
        for orient in (0, 1):
            if row:
                yield (bit == orient)*margin
                yield int(bit == orient)
            else:
                yield (bit != orient)*(den//m)
                yield (bit != orient)*(den//m)*margin


def grid_labels(i, j, m, mask, den, eps, unit, row, full):
    """The side knows only its own two counts. Full mode includes equal outputs."""
    def cost(a, b):
        return den*(a != b) if unit else (den//m)*(a-b)**2

    own = truth(mask, i, j, m)
    assert full or own == row
    for a in range(m+1):
        for t in ((0, 1) if full else (1,)):
            if row:
                yield int(i == a and own == t)
            else:
                yield cost(a, i) - eps*(2*t-1)*(truth(mask, a, j, m)-own)
    for b in range(m+1):
        if row:
            yield cost(j, b) - eps*(2*own-1)*(own-truth(mask, i, b, m))
        else:
            yield int(j == b)


def factors(x, m, mask, den, eps, unit, row, full):
    def half(z):
        return list(half_labels(z, m, den, unit, row))

    values = half(x & ((1 << m)-1)) + half(x >> m)
    values.extend(grid_labels(*counts(x, m), m, mask, den, eps, unit, row, full))
    n = 1 << m if unit else 4*m
    assert len(values) == 2*n + (3 if full else 2)*(m+1)
    assert min(values) >= 0
    return {label: v for label, v in enumerate(values) if v}


def entry(x, y):
    return sum(x[t]*y[t] for t in x.keys() & y.keys())


def paired(side):
    return {(x, y): {(i, j): a*b for i, a in u.items() for j, b in v.items()}
            for x, u in side.items() for y, v in side.items()}


def grids(totals):
    for m in (1, 2):
        for mask in range(1 << ((m+1)**2)):
            for i, j, k, l in product(range(m+1), repeat=4):
                a = truth(mask, i, j, m)
                b = truth(mask, k, l, m)
                p = truth(mask, i, l, m)
                d, h = (i != k), (j != l)
                u, v = d-(2*a-1)*(p-b), h-(2*a-1)*(a-p)
                assert min(u, v) >= 0 and u+v == d+h-(a != b)
                totals["grid"] += 1
                if a > b:
                    assert u == d-p and v == h-(1-p) and u+v == d*h
                    totals["grid cut"] += 1
        # Verify a scaled inverse for the common two-disagreement correction.
        cells = list(product(range(m+1), repeat=2))
        for a, b in product(cells, repeat=2):
            value = sum((a[0] != z[0])*(a[1] != z[1]) *
                        (1-m*(z[0] == b[0]))*(1-m*(z[1] == b[1])) for z in cells)
            assert value == m*m*(a == b)


def words(m, mask, den, eps, unit, square, totals):
    labels = {x: truth(mask, *counts(x, m), m) for x in range(1 << (2*m))}
    for full in (True, False):
        def side(row):
            return {x: factors(x, m, mask, den, eps, unit, row, full)
                    for x, value in labels.items() if full or value == row}

        rows, cols = side(True), side(False)
        for x, u in rows.items():
            for y, v in cols.items():
                goal = den*(x ^ y).bit_count() - eps*(labels[x] != labels[y])
                assert entry(u, v) == goal
                totals["full words" if full else "cut words"] += 1
        if square and not full:
            row_pairs, col_pairs = paired(rows), paired(cols)
            for (x, s), u in row_pairs.items():
                for (y, t), v in col_pairs.items():
                    left = den*(x ^ y).bit_count() - eps
                    right = den*(s ^ t).bit_count() - eps
                    assert entry(u, v) == left*right
                    totals["grouped square"] += 1


def main():
    totals = Counter()
    grids(totals)
    for m in (1, 2, 3):
        odd = sum(1 << (i*(m+1)+j)
                  for i, j in product(range(m+1), repeat=2) if i % 2 and j % 2)
        masks = range(1 << ((m+1)**2)) if m < 3 else (odd, 0xCF05, 0x7991)
        for mask in masks:
            square = m == 1 or (m == 2 and mask in (odd, 0x155, 0x079, 0x06B))
            for den, eps, unit in ((m, 1, False), (m*(1 << 60), 1, False), (1, 1, True)):
                words(m, mask, den, eps, unit, square, totals)
    print(dict(totals))


if __name__ == "__main__":
    main()
