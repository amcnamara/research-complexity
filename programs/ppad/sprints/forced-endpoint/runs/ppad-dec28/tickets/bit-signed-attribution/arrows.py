"""Test the detached edges passed to the signed triangle correspondence."""

from collections import Counter
from itertools import product

from placement import bounds, terminal


def proposals(name, table):
    """Original mutual proposals and intended half, before padding."""
    if name < 4:
        start, end = name & ~1, name | 1
        return start, end, name == 2
    i = (name >> 3) - 1
    h = (name >> 1) & 3
    if 0 <= i < len(table) and h < 3 and table[i]:
        right = (name & 1) == (table[i] > 0)
        return name & ~1, name | 1, right
    return name, name, True


def check_table(table):
    v = 16 * len(table)
    _, _, w, _ = bounds(v)
    side = w // 2

    def encode(name):
        return name if not name or proposals(name, table)[2] else v + name

    def circuit(u):
        name = u % v
        if encode(name) != u:
            return u, u
        p, s, _ = proposals(name, table)
        return encode(p), encode(s)

    active = sum(1 for a in table if a)
    assert circuit(0) == (0, v + 1)
    assert circuit(v + 1) == (0, v + 1)
    boxes = Counter()
    cells = set()
    for u in range(2 * v):
        p, s = circuit(u)
        if p != u:
            assert circuit(p)[1] == u and s == u
        if s != u:
            assert circuit(s)[0] == u and p == u
        if p == s or u == 0:
            continue
        x, y, sign, sw = terminal(v, u, 1 if s > p else -1, p == u)
        if u == v + 1:
            assert (x, y, sign, sw) == (w - 13, 9 * v + 13, 1, 0)
        assert (x, y) not in cells
        cells.add((x, y))
        boxes[x // side, y // side] += sign
    d = 3 * sum(table) - 1
    assert len(cells) == 6 * active + 3
    assert boxes == {(1, 0): 1 - d, (2, 0): d}
    assert all(boxes.values()) and (d > 0) == (sum(table) > 0)
    return len(cells)


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    cases = faces = 0
    for width in range(4):
        for signed in product((-1, 0, 1), repeat=1 << width):
            faces += check_table(signed)
            cases += 1
    print("signed tables", cases, "terminal triangles", faces)
