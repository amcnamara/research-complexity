"""Separate exact checks of the register scores and a projected contact."""
from fractions import Fraction as F
from itertools import product


def scores():
    d, m, t = 3, 2, 2
    paths = list(product(range(2**d), repeat=t))
    count = 0
    for v in paths:
        for a in paths:
            provisional = actual = 0
            for h, (mask, end) in enumerate(zip(a, v)):
                # Twice the score at z_v, read directly from the nonzero coordinates.
                A = [mask >> i & 1 for i in range(d)]
                V = [end >> i & 1 for i in range(d)]
                payload = sum(vv*(1-2*aa)+aa for aa, vv in zip(A, V))
                close = sum(4*vv*(1-aa) for aa, vv in zip(A, V))
                assert payload == (mask ^ end).bit_count()
                assert close == 4*(end & ~mask).bit_count()
                for j, s in enumerate([payload]*m+[close]):
                    w = 2+h+j
                    provisional = w*provisional+s
                    actual = (w+3)*actual+s
                    assert actual >= provisional >= 0
                    assert (actual == 0) == (provisional == 0) == (v[:h+1] == a[:h+1])
                    count += 1
    return count


def polygon():
    # P0 square, plus Z with inward normals (1,1), (1,-1).
    # Anchors at sums over the two new facets. All omitted facet margins survive.
    old = list(product((-1, 1), repeat=2))
    thick = [(0, 0), (2, 2), (2, -2)]
    vertices = [(a+c, b+d) for a, b in old for c, d in thick]
    anchor = [(0, -2), (0, 2)]
    directions = list(product(range(-6, 7), repeat=2))
    eps = F(1, 8)
    augmented = vertices + [(a+c, b+d) for a, b in anchor
                             for c, d in product((-eps, eps), repeat=2)]
    def support(points, x, y):
        return min(x*a+y*b for a, b in points)
    for x, y in directions:
        if (x, y) == (0, 0):
            continue
        true = support(vertices, x, y)
        for i, (a, b) in enumerate(anchor):
            if x*a + y*b == true:
                assert x > 0 and y == (1-2*i)*x
        if abs(x)+abs(y) == 1:
            assert support(augmented, x, y) == true
    # P has exactly these six halfspaces by direct inspection of the horizontal slices.
    for a, b in vertices:
        assert -3 <= b <= 3 and max(-1, abs(b)-2) <= a <= 3
    corners = {(-1, -1), (-1, 1), (1, -3), (1, 3), (3, -3), (3, 3)}
    assert corners <= set(vertices)
    return len(directions)-1


if __name__ == "__main__":
    print("prefix checks", scores(), "polygon directions", polygon())
