"""Finite checks on the wrapper, using the terminal patterns of KPPY (21) as input."""

from collections import Counter
from itertools import product


def bounds(v):
    size = 64*v
    w = 144*v
    r = w + 9*v
    return r-size, r, w, size


def check_strip(v):
    l, r, w, size = bounds(v)
    assert w//2 < l < w < r < w+w//2 and 2+size < w//2

    def row(x, y):
        if y == 0:
            return {w-1: 0, w: 1}.get(x, 2)
        if x < l or x > r:
            return 2
        if y == 1:
            return int(x >= w)
        assert y == 2
        # The left boundary at (0, j) in (Coloring), after the swap.
        return int(r-x <= 3)

    for x, y in product(range(l-1, r+1), range(2)):
        a, b = row(x, y), row(x+1, y)
        c, d = row(x+1, y+1), row(x, y+1)
        assert len({a, b, c}) < 3 and len({a, c, d}) < 3
    return 4*(r-l+2)


def terminal(v, u, sense, source):
    """Return cell, sign and literal southwest label."""
    l, r, w, size = bounds(v)
    assert 1 <= u < 2*v and sense in (-1, 1)
    a = 9*u+3
    coords = [(a, a), (a-sense, a+sense),
              (a-sense, a) if source else (a, a+sense)]
    swapped = {(r-j, i+2): tag for (i, j), tag in zip(coords, (1, 0, 2))}
    x, y = (min(col) for col in zip(*swapped))
    sw, ne = (x, y), (x+1, y+1)
    tri = (sw, (x+1, y), ne) if (x+1, y) in swapped else (sw, ne, (x, y+1))
    assert set(tri) == set(swapped)
    a, b, _ = (swapped[pt] for pt in tri)
    sign = 1 if (b-a) % 3 == 1 else -1
    assert sign == (-1 if source else 1)
    assert all((xx >= w) == (u < v) for xx, _ in swapped)
    assert l < x < r-1 and 2 < y < size
    return x, y, sign, swapped[sw]


def crowded():
    # Graph 0->8, 11->9, 12->10. Place sources left, sinks right.
    v = 16
    _, _, w, _ = bounds(v)
    boxes = Counter()
    labels = []
    for original, sink in [(0, 8), (11, 9), (12, 10)]:
        u = 0 if not original else v+original
        sense = 1 if sink > u else -1
        x, y, sign, sw = terminal(v, sink, sense, False)
        boxes[x//36, y//36] += sign
        labels.append(sw)
        if original:
            x, y, sign, _ = terminal(v, u, sense, True)
            boxes[x//36, y//36] += sign
    assert boxes[w//36+1, 2] == 3 and labels == [0, 1, 1]
    assert sum(boxes.values()) == 1
    print("three sinks in one fine box, signs +++, southwest labels", labels)


def check():
    strips = patterns = 0
    for k in range(1, 10):
        v = 1 << k
        strips += check_strip(v)
        for u, sense, source in product(range(1, 2*v), (-1, 1), (False, True)):
            terminal(v, u, sense, source)
            patterns += 1
    print("tested strip triangles", strips, "terminal patterns", patterns)
    crowded()


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    check()
