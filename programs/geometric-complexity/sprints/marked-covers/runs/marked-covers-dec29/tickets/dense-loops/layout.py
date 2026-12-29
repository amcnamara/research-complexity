"""Integer grid for network.md and grid.md. No colors or weights are inputs.

Run with n for dimensions and bounds. With --stream, follow the header by
one JSON object per middle level in diagram order, starting at y=9. Slots
are one-based. A level either lists all disjoint signed crossings (empty
means idle) or all windows with literal local words and closed grid paths.
The end caps are consecutive pairs on both sides, starting down slot one.
This prints the marked diagram on the grid, before tetrahedral subdivision.
"""

import argparse
import json


Q = 15
HEIGHT = 9 * 254 + 1


def bounds(n):
    if n < 1:
        raise ValueError("positive size required")
    k = n + 1
    b = 2 * k + 1
    rows = 4 * (30 * k + b) - 1
    middle = 16 * (360 * rows + 32 * n) + HEIGHT * (n + 1)
    width, height = 8 * (2 * b + 2), middle + 18
    cubes = width * height * 16
    intervals = 2 * b * middle + 6 * b
    exterior = 4 * 72 * 2048
    pieces = 16 * exterior * 7 * 6 * Q
    collar = 10 * 27 * pieces ** 2 + 10
    return dict(n=n, strands=2 * b, slope=[1, Q], width=width, height=height,
                depth=[-8, 8], intervals=intervals, marks=n * (n + 1) // 2,
                crossings=240 * (4*k+1) * (62*k+1) - 1190*k + 16*n*(n-1),
                max_tets=24 * (144*cubes + 9*Q*intervals
                               + (exterior+6*Q)*intervals*collar),
                max_star=24 * (16*72 + 6*Q + 2*(exterior+6*Q)*collar),
                max_length=2 * sum(16 * abs(j) + 30 for j in probe(n > 1)))


def matched(n, t):
    return range(1 + t % 2, n, 2)


def interchange(n, t, undo=False):
    for h in (reversed(range(16)) if undo else range(16)):
        offset = h // 4 + 3 - h % 4
        sign = -1 if undo else 1
        yield tuple(sign * (4*p - 2 + offset) for p in matched(n, t))


def network(n):
    """Yield (letters, windows). None in letters specifies a reading level."""
    tags = list(range(1, n + 1))
    yield None, [(4*i - 2, (i,)) for i in tags]
    for t in range(n):
        pairs = []
        for p in matched(n, t):
            pairs.append((4*p - 2, (tags[p-1], tags[p])))
            tags[p-1], tags[p] = tags[p], tags[p-1]
        yield None, pairs
        for row in interchange(n, t):
            yield row, []
    for t in reversed(range(n)):
        for row in interchange(n, t, True):
            yield row, []


def slots(n):
    """The rows with signed exponents, before parallel expansion."""
    k = n + 1
    b = 2*k + 1
    source = [a for i in range(1, k+1) for j in [2*i-1, 2*i]*5
              for a in (1-2*j, 2*j, 2*j-1)]
    for letter in source:
        for start in (2, 1):
            yield [(i, 240 + (letter == i) - (letter == -i))
                   for i in range(start, 2*b, 2)]
    for r in range(1, 4*b):
        yield [(-i, 240 if r == 2*b else 120) for i in range(1 + r % 2, 2*b, 2)]
    for letter in reversed(source):
        for start in (1, 2):
            yield [(-i, 240 - 120 * ((letter == i) - (letter == -i)))
                   for i in range(start, 2*b, 2)]


def expanded(n):
    for row in slots(n):
        for step in range(360):
            yield tuple(i for i, count in row if step < count)


def probe(pair):
    """Read X,Y,Z on local geometric slots -1,2,4, then -5,6,8."""
    single = [-1] + [-1, 2, 4] * 5
    if not pair:
        return single
    r, s = [-5, 6, -5, 8], [6, -5, 8, 6]
    switch = [-1] + (([-1] + r) * 15 + s) * 3
    return single + [-i for i in reversed(switch)]


def turns(word):
    """Waypoints relative to the left and top of one window."""
    y = 1
    yield 1, y, 5
    for letter in word:
        c = 8 * abs(letter) - 4
        u = 2 if letter > 0 else -2
        for x, z in ((c, 5), (c, 2), (c-u, 2), (c-u, -2), (c+u, -2),
                     (c+u, 2), (c, 2), (c, 5), (1, 5)):
            yield x, y, z
            if y < 9 * len(word):
                yield x, y + 1, z
            y += 1
    yield 1, y - 1, 6
    yield 1, 1, 6
    yield 1, 1, 5


def vertices(first, y_start, word):
    """Unit grid walk, repeating the first vertex at the end."""
    def place(p):
        return 8 * first + p[0], y_start + p[1], p[2]

    path = turns(word)
    p = list(next(path))
    yield place(p)
    for q in path:
        axis, = (a for a in range(3) if p[a] != q[a])
        delta = 1 if p[axis] < q[axis] else -1
        while p[axis] != q[axis]:
            p[axis] += delta
            yield place(p)


def stream(n):
    data = bounds(n)
    yield data
    y = 9
    for row, windows in network(n):
        if row is not None:
            yield dict(y=y, crossings=row)
            y += 16
        else:
            marks = []
            for first, indices in windows:
                word = probe(len(indices) == 2)
                marks.append(dict(first=first, indices=indices, word=word,
                                  vertices=list(vertices(first, y, word))))
            yield dict(y=y, marks=marks)
            y += HEIGHT
    for row in expanded(n):
        yield dict(y=y, crossings=row)
        y += 16
    assert y + 9 == data["height"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("--stream", action="store_true")
    args = parser.parse_args()
    if args.stream:
        for item in stream(args.n):
            print(json.dumps(item, separators=(",", ":")))
    else:
        print(json.dumps(bounds(args.n), indent=2))
