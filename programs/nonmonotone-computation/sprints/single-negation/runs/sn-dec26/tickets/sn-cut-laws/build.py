"""Construct the weighted balanced cuts and replay both target equations."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import lcm


def golay(n):
    """Two complementary sign sequences of length a power of two."""
    assert n > 0 and n & (n - 1) == 0
    a = b = (1,)
    while len(a) < n:
        a, b = a + b, a + tuple(-x for x in b)
    return a, b


def gs(m):
    """Goethals-Seidel array of order m+4, normalized down column zero."""
    a, b = golay(m // 4)
    n = len(a) + 1
    seq = (a + (1,), a + (-1,), b + (1,), b + (-1,))
    # C(r,c)=s[c-r], reversal sends c to -c modulo n.
    # Off the diagonal the first row/column of blocks uses CR.
    # The remaining off-diagonal blocks use transpose(C) R.
    spec = ((1, 2, 3, 4), (-2, 1, 4, -3), (-3, -4, 1, 2), (-4, 3, -2, 1))
    for i, blocks in enumerate(spec):
        for r in range(n):
            row = []
            for j, label in enumerate(blocks):
                s = seq[abs(label) - 1]
                sign = 1 if label > 0 else -1
                for col in range(n):
                    index = col - r if i == j else (-col - r if i*j == 0 else col + r)
                    row.append(sign * s[index % n])
            yield tuple(row[0] * x for x in row)


def length(m):
    return 2 * m if m < 4 else m + 4


def independent(m):
    """Return m pairwise independent fair signs on L_m distinct rows."""
    if m <= 4:
        # Include the coordinate forms to distinguish all sample points.
        return [tuple((-1)**((x & j).bit_count()) for j in range(1, m + 1))
                for x in range(2*m)]
    return [row[1:m+1] for row in gs(m)]


def law(n):
    assert n >= 4 and n & (n - 1) == 0
    m = 1
    while m < n:
        w = Fraction(m, (n-1)*length(m))
        for z in independent(m):
            yield w, (z + tuple(-x for x in z)) * (n // (2*m))
        m *= 2


def check_order(m):
    h = list(gs(m))
    assert len(h) == m + 4
    assert all(len(row) == m+4 and row[0] == 1 and set(row) <= {-1, 1} for row in h)
    bits = [sum((x == 1) << j for j, x in enumerate(row)) for row in h]
    assert all(2*(x ^ y).bit_count() == m+4 for x, y in combinations(bits, 2))


def check_law(n):
    rows = list(law(n))
    t = n + 4*(n.bit_length() - 1) - 6
    assert len(rows) == len(set(y for w, y in rows)) == t
    assert all(w > 0 and len(y) == n and set(y) == {-1, 1} and sum(y) == 0 for w, y in rows)
    base = lcm(*(w.denominator for w, y in rows))
    counts = [int(w * base) for w, y in rows]
    assert sum(counts) == base
    # Integer masks for each weight class avoid floating arithmetic.
    by_weight = Counter(counts)
    masks = [(w, sum(1 << i for i, v in enumerate(counts) if v == w)) for w in by_weight]
    positive = [sum((x == 1) << i for i, x in enumerate(col))
                for col in zip(*(y for w, y in rows))]
    for a, b in combinations(positive, 2):
        for hit in (a | b, ~a | ~b):
            value = sum(w * (block & hit).bit_count() for w, block in masks)
            assert 4*(n-1)*value == (3*n-2)*base
    print(f"N={n:4d}  t={t:4d}  mass levels={len(masks)}  signed pairs={n*(n-1)}")


if __name__ == "__main__":
    for k in range(2, 11):
        if k >= 3:
            check_order(1 << (k-1))
        check_law(1 << k)
