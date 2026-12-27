"""Exact integer checks of the full rectangle and per-entry bit budget.

For small blocks use orthogonal sign patterns and a rational reflection of
the diagonal square root. This tests the factor identities independently of
the existence proof for arbitrary block size.
"""

from itertools import product
from math import isqrt

T = 1024


def parity(mask, x):
    return (mask & x).bit_count() % 2


def rounded(num, den, square):
    """Nearest integer to num*sqrt(square)/den. Compare squared integers."""
    rad = num*num*square
    a = isqrt(rad)//den
    a += 4*rad >= den*den*(2*a+1)**2
    return a if num >= 0 else -a


def test(n, rows):
    m = len(rows)
    size = 1 << n
    words = range(size)
    q2 = (32*m)**2
    scale = m*q2
    control = sum(1 << j for j in range(n)
                  if 2*sum((a >> j) & 1 for a in rows) > m)
    light = [a ^ control for a in rows]
    colors = [parity(control, x) for x in words]
    outputs = [tuple(parity(row, x) for row in rows) for x in words]
    totals = [[0]*size for _ in words]
    width = peak = nonzero_cross = 0

    def emit(lhs, rhs, flip=0, copies=1):
        # Restrict to two rectangles. Copies are never folded into factor entries.
        nonlocal width, peak
        assert min(lhs) >= 0 and min(rhs) >= 0
        for side in range(2):
            left = [(i, a) for i, a in enumerate(lhs) if a and colors[i] == side]
            right = [(j, b) for j, b in enumerate(rhs) if b and colors[j] == side ^ flip]
            if not left or not right:
                continue
            assert all(lhs[x]*rhs[x] == 0 for x in words if not flip and colors[x] == side)
            width += copies
            peak = max(peak, max(a for _, a in left), max(b for _, b in right))
            for i, a in left:
                for j, b in right:
                    totals[i][j] += a*b*copies

    def distance(values, weight, flip):
        for bit in range(2):
            emit([weight*(s == bit) for s in values], [int(s != bit) for s in values], flip)

    def carry(a, b, weight, flip):
        states = [2*parity(a, x) + parity(b, x) for x in words]
        for i in range(4):
            emit([2*weight*(s == i) for s in states], [int(s == 3-i) for s in states], flip)

    def square(coef, indices, weight, copies, keep_parity):
        values = [sum(c*((x >> j) & 1) for j, c in zip(indices, coef)) for x in words]
        bottom = min(values)
        values = [a-bottom for a in values]
        span = max(values)
        for _ in range((max(1, span)-1).bit_length()):
            center = span//2
            high = [max(0, a-center) for a in values]
            low = [max(0, center-a) for a in values]
            emit([4*weight*a for a in high], low, copies=copies)
            emit([4*weight*a for a in low], high, copies=copies)
            values = [abs(a-center) for a in values]
            span -= center
        assert max(values) <= 1
        if not keep_parity:
            distance(values, weight, 0)

    # Interleave positions to exercise nonconsecutive and unequal blocks.
    p = (n+m-1)//m
    blocks = [list(range(j, n, p)) for j in range(p)]
    for block in blocks:
        r = len(block)
        assert 1 <= r <= m
        labels = 1 << (r-1).bit_length()
        assert T % labels == 0
        gram = [[0]*r for _ in block]
        for row in light:
            for h in range(labels):
                line = [(-1)**parity(h, i) * ((row >> j) & 1) for i, j in enumerate(block)]
                for i, j in product(range(r), repeat=2):
                    gram[i][j] += (q2//labels)*line[i]*line[j]
                square(line, block, m*m, T//labels, True)
        assert all(gram[i][j] == 0 for i in range(r) for j in range(r) if i != j)
        assert all(2*gram[i][i] <= scale for i in range(r))

        # Orthogonal reflection I-2vv'/|v|^2, with v=(1,2,...,r).
        den = sum(i*i for i in range(1, r+1))
        u = [[rounded(den*(i == j)-2*(i+1)*(j+1), den,
                      7*scale//8 - gram[j][j]) for j in range(r)] for i in range(r)]
        for line in u:
            square(line, block, 1, 1, False)
        for i, pos in enumerate(block):
            rem = [scale*(i == j)-gram[i][j]-sum(line[i]*line[j] for line in u)
                   for j in range(r)]
            assert sum(abs(a - (scale//8)*(i == j)) for j, a in enumerate(rem)) <= 33*m**3
            nonzero_cross += sum(a != 0 and i != j for j, a in enumerate(rem))
            center = sum(max(a, 0) for j, a in enumerate(rem) if i != j)
            margin = [abs(sum(a*((x >> j) & 1) for a, j in zip(rem, block))-center)
                      for x in words]
            assert max(margin) <= 161*m**3
            for b in range(2):
                left = [margin[x]*(((x >> pos) & 1) == b) for x in words]
                right = [int(((x >> pos) & 1) != b) for x in words]
                emit(left, right)
                emit(right, left)

    for a in light:
        prefix = 0
        for block in blocks:
            term = sum(a & (1 << j) for j in block)
            carry(prefix, term, q2, 0)
            prefix ^= term
        assert prefix == a
        distance([parity(a, x) for x in words], q2, 1)
    prefix = 0
    for j in range(n):
        mask = 1 << j
        if mask & control:
            carry(prefix, mask, scale, 1)
            prefix ^= mask
        else:
            distance([parity(mask, x) for x in words], scale, 1)
    assert prefix == control

    assert width <= 4200*(m+n)*m.bit_length()
    assert peak <= 2048*m**3
    assert max(peak, scale).bit_length() <= 12*m.bit_length()
    for x, y in product(words, repeat=2):
        out = sum(i != j for i, j in zip(outputs[x], outputs[y]))
        assert totals[x][y] == scale*(x ^ y).bit_count() - q2*out
    print("N,m", n, m, "width", width, "peak", peak, "off-diagonal", nonzero_cross)
    return size*size, nonzero_cross


if __name__ == "__main__":
    cases = [(1, [1]), (6, [0]), (7, [127]), (6, [37, 37, 37]),
             (5, [19, 22, 10, 4]), (7, [117, 109, 90]),
             (6, [51, 53, 13, 25, 41, 42]), (5, [17, 30, 0, 1, 30, 0, 31]),
             (6, [63, 61, 59, 55, 47, 31, 1, 1, 3, 5, 9, 17, 33, 15, 16, 48, 0])]
    data = [test(n, rows) for n, rows in cases]
    assert sum(t[1] for t in data) > 0
    print("ordered pairs", sum(t[0] for t in data))
