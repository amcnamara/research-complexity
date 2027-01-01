"""Exact geometric controls for the pruned rank argument. No random samples."""

from itertools import combinations, product

U, V, T = 1, 2, 4
WORDS = range(16)
RATIOS = (1, 2, 3)
ACTIONS = ("left", "right", "keep")
# Each side consists of a block and a singleton. Third entry is the weight.
LEFT = ((U, 0, 2), (3, 1, 5), (8, 1, 7))
RIGHT = ((V, 0, 3), (6, 1, 11), (9, 1, 13))


def normal(x):
    bits = tuple((x >> i) & 1 for i in range(4))
    return (1,) + tuple(-a for a in bits) + tuple(-a * b for a, b in combinations(bits, 2))


def image(x, b, kind, h):
    """Apply the specified image rule to a list of smaller gaps."""
    if kind == "ordinary":
        return h[x]
    if kind == "interior":
        return h[x] + b * sum(h)
    if kind == "zero":
        return h[x] + b * (x.bit_count() - 1) * h[0]
    if kind == "slack":
        return h[x] + b * (x & 1) * (h[T] - h[U] + h[V])
    raise ValueError(kind)


def row(x, b, kind):
    return tuple(image(x, b, kind, h) for h in zip(*(normal(z) for z in WORDS)))


def exceptional_contacts():
    for kind in ("ordinary", "interior", "zero", "slack"):
        for x in WORDS:
            assert row(x, 0, kind) == normal(x)
    # A zero leaf makes an absolute value comparison switch on a whole wall.
    zero = row(0, 1, "zero")
    pure = row(U, 0, "zero")
    assert not any(zero)
    assert tuple(2 * (a - 3 * b) for a, b in zip(zero, pure)) == tuple(
        -6 * a for a in normal(U)
    )
    # At center gap b, the two b=1 leaves have weighted gaps 3 and 1.
    # Their x-3y comparison is tied. Both labels are slack at the center.
    x, y = row(U, 1, "slack"), row(V, 1, "slack")
    for v in (x, y):
        assert v != tuple(v[0] * a for a in normal(T))
    assert tuple(2 * (3 * a - 3 * b) for a, b in zip(x, y)) == tuple(
        6 * a for a in normal(T)
    )


def arm(mode, x, y, absolute=False):
    if mode == "left":
        return x
    if mode == "right":
        return y
    assert mode == "keep"
    return max(x, y) if absolute else min(x, y)


def modes(centered):
    # With gaps b at the center, x=0 and both other leaves are positive.
    # The two signs and the join are all strict. At the origin all tie.
    if centered:
        return (("right", "left", "left"),)
    return tuple(product(ACTIONS, repeat=3))


def side(spec, mask, kind, gaps):
    x, y, z = (w * image(q, b, kind, gaps) for q, b, w in spec)
    p, q = x - 3 * y, y - 3 * x
    block = 4 * (x + y) - arm(mask[0], p, -p, True) - arm(mask[1], q, -q, True)
    assert block in (8 * x, 8 * y, 2 * (x + y), 6 * (x + y))
    return arm(mask[2], block, z)


def contact(x):
    return tuple((i ^ x).bit_count() for i in WORDS)


def patch(scale, j, offset):
    # Scale all prices by 2^scale. The quadratic part alone has zeros U,V,T.
    # At a simple T-wall price the two active forms are
    # 8*2*h_U = 48*(4*j+offset) and 8*3*h_V = 48*4.
    def gap(x):
        joint = ((x & 7).bit_count() - 1) ** 2 + (x >> 3)
        return (joint << scale) + (x & 1) * 3 * (4 * j + offset) + ((x >> 1) & 1) * 8

    h = tuple(gap(x) for x in WORDS)
    assert h[T] == 0 and all(h[x] > 0 for x in WORDS if x != T)
    return h


def mask_tests(kind, centered):
    assert centered or kind != "slack"
    visits = double = differences = 0
    for left, right in product(modes(centered), repeat=2):
        def sides(h):
            return side(LEFT, left, kind, h), side(RIGHT, right, kind, h)

        a, b = sides(contact(U))
        c, d = sides(contact(V))
        assert a >= 0 and b > 0 and c > 0 and d >= 0
        for acts in product(ACTIONS, repeat=len(RATIOS)):
            visits += 1
            # Terminal ties require vanishing of the entire incidence sum.
            at_u = sum(arm(mode, a, j * b) for j, mode in zip(RATIOS, acts))
            at_v = sum(arm(mode, c, j * d) for j, mode in zip(RATIOS, acts))
            if at_u or at_v:
                continue
            double += 1
            assert acts == ("keep",) * len(RATIOS)
            assert a == d == 0
            for scale, j in product((19, 143), RATIOS):
                values = []
                for delta in (-1, 0, 1):
                    f, g = sides(patch(scale, j, delta))
                    assert (f, g) == (48 * (4 * j + delta), 48 * 4)
                    values.append(tuple(arm(mode, f, i * g) for i, mode in zip(RATIOS, acts)))
                for i, (l, mid, r) in zip(RATIOS, zip(*values)):
                    assert 2 * mid - l - r == 48 * (i == j)
                    differences += 1
    assert double == (1 if centered else 64)
    return visits, double, differences


def det(x, y):
    return x[0] * y[1] - x[1] * y[0]


def alternating():
    # At the origin take (x,b) to H_x + b H_T. A shared contact of U,V
    # is compared to each of their b=1 images on the T wall.
    for scale, (a, b) in product((19, 143), ((4, 8), (8, 4))):
        values = []
        for delta in (-1, 0, 1):
            h = tuple(
                ((((x & 7).bit_count() - 1) ** 2 + (x >> 3)) << scale)
                + a * (x & 1) + b * ((x >> 1) & 1) + delta for x in WORDS
            )
            assert h[T] == delta and all(h[x] > 0 for x in WORDS if x != T)
            shared = arm("keep", h[U], h[V])
            values.append(tuple(arm("keep", shared, h[x] + h[T]) for x in (U, V)))
        jumps = tuple(2 * mid - lo - hi for lo, mid, hi in zip(*values))
        assert jumps == ((1, 0) if a < b else (0, 1))


def weight_tests(base, coeff):
    # Three rows on a two-dimensional parameter space. A common vanishing
    # evaluation, nonzero on all coefficients, is tested by determinants.
    weights = range(1, 14)
    assert all(any(v) for v in coeff)
    hits = set()
    for w in product(weights, repeat=3):
        rows = tuple(
            (x + t * a, y + t * b)
            for (x, y), (a, b), t in zip(base, coeff, w)
        )
        if any(det(p, q) for p, q in combinations(rows, 2)):
            continue
        if any(not det(p, q) for p in rows if any(p) for q in coeff):
            continue
        hits.add(w)
    assert hits
    for w in hits:
        assert any(
            all(v == w or v[:i] + v[i + 1:] != w[:i] + w[i + 1:] for v in hits)
            for i in range(3)
        )
    assert len(hits) * len(weights) <= 3 * len(weights) ** 3
    return len(hits)


def main():
    exceptional_contacts()
    alternating()
    print("Zero, slack, and alternating contact identities passed")
    totals = [0, 0, 0]
    for kind in ("ordinary", "interior", "zero", "slack"):
        for centered in (False, True):
            if kind == "slack" and not centered:
                continue
            counts = mask_tests(kind, centered)
            totals = [x + y for x, y in zip(totals, counts)]
            print(kind, "positive center" if centered else "origin", *counts)
    print("Visits, simultaneous double contacts, centered differences", *totals)
    print("Weight grid hits out of 2197 per fixture",
          weight_tests(((-1, 1), (-2, 1), (-3, 1)), ((1, 0),) * 3),
          weight_tests(((-4, 0), (0, -5), (-6, -6)), ((1, 0), (0, 1), (1, 1))),
          weight_tests(((-3, 1), (-1, -3), (-4, -2)), ((1, 0), (0, 1), (1, 1))))


if __name__ == "__main__":
    main()
