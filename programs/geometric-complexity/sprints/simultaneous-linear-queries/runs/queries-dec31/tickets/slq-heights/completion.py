"""Exact finite checks of the two steps in completion.md."""
from fractions import Fraction as F
from itertools import product


def enlarged_hull():
    # The square R contains triangle S. The axes and (1,1) are all facet
    # normals of their half sum. Test both contact and strict cases.
    r = tuple(product((-2, 2), repeat=2))
    s = ((2, -1), (-1, 2), (-1, -1))
    t = [tuple(F(x+y, 2) for x, y in zip(p, q)) for p, q in product(r, s)]
    contacts = 0
    for u, v in ((1, 0), (0, 1), (-1, 0), (0, -1), (1, 1)):
        def value(points):
            return max(u*x + v*y for x, y in points)
        h, hs, hr = value(t), value(s), value(r)
        assert h == (hs + hr)/2
        contacts += hs == h
        # Dilation about zero. An excessive factor loses an inequality.
        assert min(hr, max(h, F(5, 4)*hs)) == h
        if (u, v) == (-1, 0):
            assert min(hr, max(h, 2*hs)) > h
    assert contacts == 2
    print("dilation facets", 5, "contacts", contacts)


def rectangles(n):
    # For each row family take all admissible columns. Deleting columns
    # cannot increase how many disjoint pairs the rectangle covers.
    words = range(1 << n)
    allowed = [sum(1 << y for y in words if (x & y).bit_count() != 1) for x in words]
    disjoint = [sum(1 << y for y in words if not (x & y)) for x in words]
    best = 0
    for mask in range(1 << len(words)):
        rows = [x for x in words if mask & (1 << x)]
        cols = (1 << len(words))-1
        for x in rows:
            cols &= allowed[x]
        best = max(best, sum((disjoint[x] & cols).bit_count() for x in rows))
    assert best == 2**n
    print("spare labels", n, "families", 1 << len(words), "largest cover", best)


if __name__ == "__main__":
    enlarged_hull()
    for size in range(1, 5):
        rectangles(size)
