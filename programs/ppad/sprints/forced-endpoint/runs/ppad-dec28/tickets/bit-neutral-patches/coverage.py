"""Audit the sharp list length for central terminal columns and aligned boxes."""

from collections import Counter
from itertools import product

from patches import PORT, faces, sign, tile


def offsets(incoming):
    """Location of the full cell for each image of a terminal tile."""
    labels = tile(incoming, None)
    second = {(x, 6-y): (1-c if c != 2 else c) for (x, y), c in labels.items()}
    third = {(6-x, y): c for (x, y), c in labels.items()}
    cells = []
    for image, orientation in ((labels, 1), (second, 1), (third, -1)):
        full = [((x, y), sg) for (x, y, _), triangle in faces(6, 6)
                if (sg := sign(tuple(image[p] for p in triangle)))]
        ((cell, observed),) = full
        assert observed == orientation
        cells.append(cell)
    return cells


def check(m, h):
    # Coordinates are relative to the seam, so column -1 is on the left.
    k = 6*h
    s, n = 36*m, m*k
    length = 6*n
    local = [offsets(edge) for edge in PORT]
    candidates = {(0, j) for j in range(h, 2*h)} | {(0, j) for j in range(4*h, 5*h)}
    assert len(candidates) == k//3
    covered = Counter()
    for row, bit in product(range(n), (0, 1)):
        x = 6*(bit-1)
        bases = [(x, length+6*row), (x, 3*length-6*row-6),
                 (-x-6, 4*length+6*row)]
        sets = []
        for delta in local:
            boxes = {((x0+dx)//s, (y0+dy)//s)
                     for (x0, y0), (dx, dy) in zip(bases, delta)}
            assert len(boxes) == 3 and len(boxes & candidates) == 1
            sets.append(boxes)
        assert all(boxes == sets[0] for boxes in sets)
        covered.update(sets[0])
    assert set(covered.values()) == {s//6}
    assert sum(covered[p] for p in candidates) == 2*n
    return 2*n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    params = list(product((1, 2, 5, 9), (1, 2, 3, 7)))
    cases = sum(check(m, h) for m, h in params)
    print(len(params), "aligned geometries,", cases,
          "row-side pairs, four entry directions each")
