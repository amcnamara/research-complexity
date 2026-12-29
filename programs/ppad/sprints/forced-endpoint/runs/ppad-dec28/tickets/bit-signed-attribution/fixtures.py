"""Checks on synthetic signed rectangles. No graph search or input solver."""

from collections import Counter
from itertools import product


def coordinates(n):
    m = 1 << n
    return m, 36*m, 72*m


def paint(n, mode, marks):
    """Literal assignments. Only vertices different from 2 are stored."""
    m, _, w = coordinates(n)
    labels = {(w-1, 0): 0, (w, 0): 1}
    if mode == "right":
        labels[w, 1] = 0
    for i, z in marks.items():
        assert 0 <= i < m and z in (0, 1)
        for j in [i, i+m]:
            y = 4*(j+1)
            if mode == "inside":
                if j < m:
                    labels[w-5, y], labels[w-4, y+1] = 0, 1
            elif mode == "exact" and z == 0 and j >= m:
                labels[w-5, y], labels[w-4, y+1] = 0, 1
            else:
                tag = z if mode == "exact" else int(mode == "left")
                labels[w, y], labels[w, y+1] = tag, 1-tag
    return labels


def bit_rule(n, mode, marks, x, y):
    """Independent evaluation of the address tests in the printed encoding."""
    m, _, w = coordinates(n)
    if x in (0, 2*w) or y in (0, w):
        return {(w-1, 0): 0, (w, 0): 1}.get((x, y), 2)
    if mode == "right" and (x, y) == (w, 1):
        return 0
    j = ((y >> 2) - 1) % (1 << (w.bit_length() - 2))
    i = j & (m-1)
    if y & 2 or j >= 2*m or i not in marks:
        return 2
    second = bool(j & m)
    if mode == "inside" and second:
        return 2
    z = marks[i] if mode == "exact" else int(mode == "left")
    if mode == "inside" or (mode == "exact" and second and not z):
        return y & 1 if x == w-5+(y & 1) else 2
    return z ^ (y & 1) if x == w else 2


def census(n, mode, marks):
    m, s, w = coordinates(n)
    labels = paint(n, mode, marks)
    # No other column can carry either 0 or 1 under the bit rule.
    for x, y in product((0, w-5, w-4, w-1, w, w+1, 2*w), range(w+1)):
        assert labels.get((x, y), 2) == bit_rule(n, mode, marks, x, y)
    candidates = {(x-i, y-j) for x, y in labels for i, j in product((0, 1), repeat=2)
                  if 0 <= x-i < 2*w and 0 <= y-j < w}
    if n == 0:
        candidates = product(range(2*w), range(w))
    faces = {}
    for x, y in candidates:
        a, b, c, d = ((x, y), (x+1, y), (x+1, y+1), (x, y+1))
        for tri, verts in enumerate(((a, b, c), (a, c, d))):
            color = [labels.get(v, 2) for v in verts]
            if len(set(color)) == 3:
                faces[x, y, tri] = 1 if (color[1]-color[0]) % 3 == 1 else -1

    charge = Counter()
    for (x, y, _), sign in faces.items():
        charge[x//s, y//s] += sign
    assert sum(charge.values()) == 1
    assert set(charge) <= {(1, 0), (2, 0)}
    assert all(charge.values())  # Every occupied box is charged.
    right = charge[2, 0]
    wall = {pt: col for pt, col in labels.items() if pt[0] % s == 0 or pt[1] % s == 0}
    ports = Counter()
    for x in range(4):
        for y in range(2):
            i, j = x*s, y*s
            boundary = ([(i+k, j) for k in range(s)] + [(i+s, j+k) for k in range(s)]
                        + [(i+s-k, j+s) for k in range(s)] + [(i, j+s-k) for k in range(s)])
            pairs = [(wall.get(u, 2), wall.get(v, 2))
                     for u, v in zip(boundary, boundary[1:] + boundary[:1])]
            assert pairs.count((0, 1)) - pairs.count((1, 0)) == charge[x, y]
            ports[x, y] = pairs.count((0, 1)) + pairs.count((1, 0))

    witness = (w, 0, 1) if mode == "right" else (w-1, 0, 0)
    assert faces[witness] == 1
    if mode == "inside":
        assert wall == {(w-1, 0): 0, (w, 0): 1}
        assert (len(faces), right, sum(ports.values())) == (2*len(marks)+1, 0, 1)
    elif mode == "exact":
        tag, = marks.values()
        assert (len(faces), right) == (5, 3*tag-1)
        assert max(ports.values()) <= 3
    else:
        default = int(mode == "right")
        assert len(faces) == 1 + 4*len(marks)
        assert right == default + (2-4*default)*len(marks)
        assert max(ports.values()) <= 4
        for x, _, _ in faces:
            if len(faces) == 1:
                assert (x >= w) == (right > 0)
    return len(faces)


def check():
    cases = Counter()
    for n in range(4):
        words = range(1 << n)
        for mask in range(1 << len(words)):
            marks = {i: 0 for i in words if mask & (1 << i)}
            cases["inside"] += 1
            census(n, "inside", marks)
        for mode in ("left", "right"):
            for marks in [{}] + [{i: 0} for i in words]:
                census(n, mode, marks)
                cases[mode] += 1
        for i, tag in product(words, (0, 1)):
            census(n, "exact", {i: tag})
            cases["exact"] += 1
    print(dict(cases), "total", sum(cases.values()))


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    check()
