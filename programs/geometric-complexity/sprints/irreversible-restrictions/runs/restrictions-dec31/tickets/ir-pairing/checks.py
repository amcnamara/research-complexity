"""Exact small tests of endpoint products and the two-table quotient.
Only fixed tables on the line and on the three-dimensional simplex.
"""
from fractions import Fraction
from itertools import product


def rank(vectors):
    pivots = {}
    for row in vectors:
        x = list(map(Fraction, row))
        for j in range(len(x)):
            if not x[j]:
                continue
            if j not in pivots:
                pivots[j] = [v / x[j] for v in x]
                break
            x = [a - x[j] * b for a, b in zip(x, pivots[j])]
    return len(pivots)


def signs(d):
    return list(product((0, 1), repeat=d))


def corners(b):
    points = []
    for s in signs(len(b)):
        t = [0] * len(b)
        for i in reversed(range(len(b))):
            width = b[i] - sum(t[i+1:])
            assert width >= 1
            t[i] = s[i] * width
        points.append(t)
    return points


def paired_products(b, reflected=False):
    """Rows -I followed by the upper facet normals (tail sums).
    Return each physical row's contribution separately. Reflection
    swaps both slots AND their price multipliers at gate one.
    """
    d = len(b)
    terms = []
    for i in range(d):
        for endpoint in (0, 1):
            slot = 1 - endpoint if i == 0 and reflected else endpoint
            slack = [t[i] if slot == 0 else b[i] - sum(t[i:])
                     for t in corners(b)]
            terms.append([[a if w == i + d * slot else 0 for a in slack]
                          for w in range(2*d)])
    return terms


def vector_sum(*tables):
    return [[sum(col) for col in zip(*rows)] for rows in zip(*tables)]


def scale(c, table):
    return [[x*c for x in row] for row in table]


def combine(terms, weights=None):
    if weights is None:
        weights = [1] * len(terms)
    assert len(terms) == len(weights)
    return vector_sum(*(scale(c, t) for c, t in zip(weights, terms)))


def quotient(minus, plus):
    """Zero exactly for a shared b 1^T - W Z.
    With W = (-I, H) stacked, kill upper + H lower after centering.
    """
    d = len(minus) // 2
    out = [x-y for row, other in zip(minus, plus) for x, y in zip(row, other)]
    for i in range(d):
        z = [x + sum(col) for x, col in zip(minus[d+i], zip(*minus[i:d]))]
        out.extend(y-z[0] for y in z[1:])
    return out


def dimensions(minus, plus):
    zero = scale(0, minus[0])
    full = [quotient(x, zero) for x in minus] + [quotient(zero, y) for y in plus]
    synced = [quotient(x, y) for x, y in zip(minus, plus)]
    return len(full) - rank(full), len(synced) - rank(synced)


def segment():
    # Appended cap on an already minimal one-hinge derivative.
    # Columns are the lower and upper projected endpoints.
    for cap, length in ((1, 0), (2, 1)):
        zero = [[0, 0], [0, 0]]
        products = [[[0, 1+cap], [0, 0]], [[0, 0], [1, 0]],
                    zero, [[0, 0], [cap, 0]]]
        before = combine(products)
        after = combine(products, [Fraction(length, 1+cap), 0, 0, Fraction(length, cap)])
        assert after == [[0, length], [length, 0]]
        assert vector_sum(before, scale(-1, after)) == [[0, 2], [2, 0]]
    raw = [paired_products([a])+paired_products([1], True) for a in (4, 5)]
    assert dimensions(*raw) == (5, 1)
    for lengths in ((1, 2), (0, 1)):
        moves = []
        for a, terms, length in zip((4, 5), raw, lengths):
            kept = combine(terms, [0, Fraction(length, a), 0, length])
            assert kept == [[0, length], [length, 0]]
            moves.append(vector_sum(kept, scale(-1, combine(terms))))
        assert not any(quotient(*moves))
    assert dimensions(paired_products([1]), paired_products([2])) == (1, 0)
    print("segment kernel (all, synchronized)", dimensions(*raw), "repaired", (1, 0))


def simplex():
    a = [8, 6, 4]
    b = [9, 7, 5]
    second = paired_products(b, True)
    raw = [paired_products(p)+second for p in (a, b)]
    assert dimensions(*raw) == (9, 1)
    small = [paired_products(p) for p in (a, b)]
    assert dimensions(*small) == (0, 0)
    moves = []
    for side, terms in enumerate(raw):
        weights = [1-side] * 6 + [side] * 6
        kept = combine(terms, weights)
        assert kept == combine(small[side])
        moves.append(vector_sum(kept, scale(-1, combine(terms))))
    assert not any(quotient(*moves))
    assert moves[0] == scale(-1, combine(second))
    for x, y in zip(corners(a), corners(b)):
        # For each matched corner the displacement is a simplex vertex.
        c = [j-i for i, j in zip(x, y)]
        assert min(c) >= 0 and sum(c) <= 1
        u = y[:]
        u[0] = b[0]-sum(y)
        assert [-sum(u), *u[1:]] == [y[0]-b[0], *y[1:]]
    pts = corners(a)
    assert rank([[x-y for x, y in zip(p, pts[0])] for p in pts]) == 3
    # Both parent faces and all suffixes, including the optional
    # appended output cap at zero, one or two.
    for m in range(3):
        for z in range(2+m):
            corners([x-1+m-z for x in a])
            corners([x+z for x in b])
    print("simplex kernel (all, synchronized)", dimensions(*raw), "repaired", (0, 0))


def hidden():
    # Extra interval t2 set to zero on both marked endpoints of each side.
    realized = []
    for b in (1, 2):
        for x in (-1, 1):
            for lower in (0, b):
                slack = max(0, -x)*lower + max(0, x)*(b-lower)
                assert slack == b*max(0, x)-x*lower
        # Evaluate all formal corners using the proposed endpoints.
        for coeff in (1, -3):
            points = []
            bad = []
            for i, j in signs(2):
                second = b*j
                width = b+coeff*second
                if width < 0:
                    bad.append((i, j))
                points.append(i*width)
            if coeff == 1:
                assert not bad and max(points) > b
                realized.append(max(points))
            else:
                assert bad == [(0, 1), (1, 1)]
    assert realized[1]-realized[0] == 2
    print("unmarked extension and negative width detected")


def marked_ranks():
    # Rows of A^T. Include opposite paths which can cancel.
    chain = [[0, 0, 0, 0], [1, 0, 0, 0], [-1, 1, 0, 0], [2, -1, 1, 0]]
    eye = [[int(i == j) for j in range(4)] for i in range(4)]
    cases = 0
    # 0 neither, 1 lower only, 2 upper only, 3 both.
    for mask in product(range(4), repeat=4):
        rows = []
        # Recursive substitution for (I-D A^T)^-1 and J.
        basis, gap = [], []
        for i, state in enumerate(mask):
            if state & 1:
                rows.append([a-b for a, b in zip(eye[i], chain[i])])
            if state & 2:
                rows.append(eye[i])
            gap.append([sum(chain[i][k]*basis[k][j] for k in range(i)) for j in range(4)])
            basis.append([a+(state == 1)*b for a, b in zip(eye[i], gap[i])])
        extra = [[x for x, s in zip(row, mask) if not s]
                 for row, state in zip(gap, mask) if state == 3]
        assert rank(rows) == 4 - mask.count(0) + rank(extra)
        cases += 1
    print("endpoint rank patterns", cases)


if __name__ == "__main__":
    segment()
    simplex()
    hidden()
    marked_ranks()
