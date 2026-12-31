"""Exact pre-launch controls for cost-of-convolution. Run with python3 -B controls.py."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def vertices(rows):
    """All vertices of bounded intersections, including points and segments."""
    result = set()
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        det = a * e - b * d
        if det:
            x, y = Fraction(c * e - b * f, det), Fraction(a * f - c * d, det)
            if all(i * x + j * y <= k for i, j, k in rows):
                result.add((x, y))
    return result


def closed_box(r):
    return [(1, 0, r), (-1, 0, r), (0, 1, r), (0, -1, r)]


def diamond(r):
    return [(i, j, r) for i, j in product((-1, 1), repeat=2)]


def fiber(point, visible, negative):
    """Count closed intersections of the marked rows in the negative lift."""
    x, y = point
    rows = negative + [(a, b, h - a * x - b * y) for a, b, h in visible]
    corners = vertices(rows)
    closed = int(bool(corners))
    # Every nonempty intersection of tight rows is a face containing a vertex.
    # Distinguish duplicate inequalities by index.
    simplices = set()
    for u, v in corners:
        tight = [i for i, (a, b, h) in enumerate(negative) if a * u + b * v == h]
        simplices.update(active for active in subsets(tight) if active)
    nerve = sum((-1) ** (len(active) - 1) for active in simplices)
    return closed, nerve, closed - nerve


def plane():
    comparisons = 0
    for c, q in ((1, 1), (2, 1), (1, 2)):
        # The square plus a diamond has four axis bounds and four diagonal bounds.
        positive = closed_box(c + q) + diamond(2 * c + q)
        negative = diamond(q)
        grid = tuple(Fraction(i, 2) for i in range(-9, 10))
        for point in product(grid, repeat=2):
            expected = int(max(map(abs, point)) <= c)
            for rows in (negative, negative + [negative[0]]):
                assert fiber(point, positive, rows)[2] == expected
                comparisons += 1
    bad = fiber((Fraction(3, 2), Fraction(3, 2)), closed_box(2), diamond(1))
    assert bad == (1, 2, -1)
    good = fiber((Fraction(3, 2), Fraction(3, 2)), closed_box(2) + diamond(3), diamond(1))
    assert good == (1, 1, 0)
    return comparisons, good, bad


def hidden_cube(d):
    """Euler weight of the open cube, computed by deleting labeled closed facets."""
    labels = tuple(product(range(d), (0, 1)))
    return sum((-1) ** len(active) for active in subsets(labels)
               if len({i for i, side in active}) == len(active))


def intervals():
    comparisons = 0
    for d in range(5):
        hidden = hidden_cube(d)
        assert hidden == (-1) ** d
        for c, q in product(range(3), repeat=2):
            for i in range(-12, 13):
                x = Fraction(i, 2)
                lo, hi = max(0, -x), min(q, c + q - x)
                closed = int(lo <= hi)
                removed = sum(lo <= v <= hi for v in (0, q)) if q else 0
                raw = (closed - removed) * hidden
                assert (-1) ** (d + int(q > 0)) * raw == int(0 <= x <= c)
                comparisons += 1
    return comparisons


def directions():
    """Small instances of the direct type A image test in LITERATURE.md."""
    counts = []
    for n in range(1, 8):
        words = list(product((0, 1), repeat=n))
        points = [x + tuple(a * b for a, b in combinations(x, 2)) for x in words]
        # Lexicographic order fixes a common orientation for parallel binary chords.
        lines = {tuple(b - a for a, b in zip(x, y)) for x, y in combinations(points, 2)}
        assert len(lines) == comb(2**n, 2)
        counts.append(len(lines))
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization so assertions are checked.")
    count, good, bad = plane()
    print("planar comparisons", count, "good", good, "bad", bad)
    print("interval and hidden-cube comparisons", intervals())
    print("distinct binary directions at n=1 through 7", directions())
