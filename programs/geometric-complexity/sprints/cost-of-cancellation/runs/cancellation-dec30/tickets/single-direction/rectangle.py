"""Exact replay on the two-payment face. Run with Python 3, assertions on."""

from fractions import Fraction as F
from itertools import product

L, P = F(127, 128), 5
A = L / 2
corners = list(product((-A, A), (0, L)))
zero, axial, kink = (0, 0, 0), (0, 1, 0), (-A, 0, 1)
words = list(product((0, 1), repeat=6))


def add(*points):
    return tuple(map(sum, zip(*points)))


def scale(t, point):
    return tuple(t * v for v in point)


def val(point, x, y):
    c, dx, dy = point
    return c + x * dx + y * dy


def score_loss(word, x, y):
    i, j, a, b, c, d = word  # selectors, left ends, right ends
    # At selector i the two cross edges pay b and d respectively.
    first = a*y + c*(L-y) + b*(L+A+x) + d*(2*L-A-x)
    second = 2*L*(c+d)
    return P*(i+j-1)**2 - L*(a+b)*(c+d) + i*first + j*second


def generator(word):
    base = score_loss(word, 0, 0)
    return -base, base-score_loss(word, 1, 0), base-score_loss(word, 0, 1)


def weights(x, y):
    return tuple(s*t for s, t in product(((A-x)/L, (A+x)/L), ((L-y)/L, y/L)))


def slack(point):
    return tuple(-val(point, *w) for w in corners)


points = [generator(word) for word in words]
cap = 1 + max(sum(slack(point)) for point in points)


def bounded(point):
    s = slack(point)
    return s + (cap-sum(s),)


def check(rows, columns, width):
    hits = {True: 0, False: 0}
    assert all(len(c) == width and min(c) >= 0 for c in columns.values())
    for (x, y), h, f in rows:
        assert len(f) == width and min(f) >= 0
        for word, point in zip(words, points):
            assert score_loss(word, x, y) == -val(point, x, y) >= 0
        for b, g in columns.items():
            slack_value = h - val(b, x, y)
            assert sum(a*t for a, t in zip(f, g)) == slack_value >= 0
            hits[slack_value == 0] += 1
    assert all(hits.values())
    return len(columns), hits[True], hits[False]


def menu(root, tilt):
    k = root**2
    end = (tilt, k, 0)
    vertices = end, add(end, kink), scale(-1, end), (2*L, 0, 0)
    cols = {}
    for point, i in product(points, range(5)):
        bary = tuple(int(i == j) if i < 4 else F(1, 4) for j in range(4))
        z = add(*(scale(t, v) for t, v in zip(bary, vertices)))
        cols.setdefault(add(point, z), slack(point) + bary)
    rows = []
    center = -F(tilt, k)
    xs = {-A, -A/2, 0, A/2, A, center, center-2*L/k, center+2*L/k}
    for x, y in product(sorted(xs), (0, A, L)):
        values = [val(v, x, y) for v in vertices]
        h = max(values)
        assert h == max(k*x+tilt+max(0, y-A), -k*x-tilt, 2*L)
        if x == center:
            assert h == 2*L > max(values[:3])
        if x == 0 and tilt:
            assert h == max(values[:2]) > max(values[2:])
        if x >= A/2:
            assert h == max(values[:2]) > max(values[2:])
        if x <= -A/2:
            assert h == values[2] > max(*values[:2], values[3])
        rows.append(((x, y), h, weights(x, y) + tuple(h-u for u in values)))
    print("menu", k, tilt, len(rows), *check(rows, cols, 8))


def segment(h):
    return max(0, h), max(0, -h)


def glued():
    # Points of T0, including each corner ray on the cut and an interior point.
    base = [zero, (-cap/8, 0, 0)]
    base += [scale(cap/(2*L), v) for v in
             ((-A, 1, 0), (-A, -1, 0), (0, 0, -1), (-L, 0, 1))]
    cols = {}
    collisions = 0
    grid = (-1, F(-1, 3), 0, F(1, 3), 1)
    for point, t, u, s in product(points, base, (0, F(1, 2), 1), grid):
        plus, minus = segment(s)
        z = add(t, scale(u, kink), scale(s, axial))
        b = add(point, z)
        g = bounded(point) + bounded(t) + (1-u, u, 1-minus, minus, 1-plus, plus)
        assert min(g) >= 0
        if cols.setdefault(b, g) != g:
            collisions += 1
    assert collisions
    rows = []
    for x, y in product((-A, -A/2, 0, A/2, A), (0, A/2, A, 3*A/2, L)):
        p, q = max(0, y-A), 0
        a, b = p+max(0, -x), max(0, x)
        assert (a == p) == (x >= 0) and (b == q) == (x <= 0)
        h = max(p+b, a+q)
        assert h == a+b == p+abs(x)
        assert (p+b == a+q) == (x == 0)
        f = (weights(x, y)+(0,))*2 + segment(y-A) + segment(-x) + segment(x)
        rows.append(((x, y), h, f))
    print("glued", collisions, len(rows), *check(rows, cols, 16))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    for root in (16, 128):
        for tilt in (0, root):
            menu(root, tilt)
    glued()
