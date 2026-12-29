"""Synthetic diagonal tile table and replay. Only standard Python is used."""
from functools import cache
from itertools import product
from pathlib import Path
import re

# Side numbering and integer lift follow bit-simplex/tiles.py at
# fb0fae733ce53be686e7822620146b7c4942fc58. Here subtiles can be rectangular.
B, R, T, L = range(4)
DIR = ((0, -1), (1, 0), (0, 1), (-1, 0))
X = (0, 5, 11, 16)
ROUTE = (
    ((1, 0),),
    ((2, 1), (2, 0), (1, 0)),
    ((1, 2), (0, 2), (0, 1), (0, 0), (1, 0)),
    ((0, 1), (0, 0), (1, 0)),
)


def boundary(w, h, ports):
    # Traverse each side counterclockwise. Offsets refer to increasing Cartesian order.
    xs, ys = w // 2 - (w % 2 == 0), h // 2 - (h % 2 == 0)
    rim = ([(i, 0, B) for i in range(w)] + [(w, i, R) for i in range(h)] +
           [(i, h, T) for i in range(w, 0, -1)] + [(0, i, L) for i in range(h, 0, -1)])
    result = {}
    for x, y, side in rim:
        k = y - ys if side % 2 else x - xs
        signed = ports[side] * (1 if side < 2 else -1)
        result[x, y] = (signed * (k + 1)) % 3 if k in (0, 1) else 0
    return result


def dist(p, q):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]))


@cache
def rect(w, h, ports):
    rim = boundary(w, h, ports)
    points = list(product(range(w + 1), range(h + 1)))
    if sum(ports):
        assert sum(map(abs, ports)) == 1
        return {p: rim.get(p, 0) for p in points}
    lift = {}
    z = 0
    for p, c in rim.items():
        z += (c - z + 1) % 3 - 1
        lift[p] = z
    assert z == 0
    assert all(abs(lift[p] - lift[q]) <= dist(p, q) for p, q in product(rim, repeat=2))
    cap = max(lift.values())
    data = {p: min(cap, min(k + dist(p, q) for q, k in lift.items())) % 3 for p in points}
    assert all(data[p] == c for p, c in rim.items())
    return data


@cache
def tile(ports, center=True):
    if not center or not sum(ports):
        return rect(16, 16, ports)
    assert sum(map(abs, ports)) == 1
    start = next(i for i in range(4) if ports[i])
    # Reverse signs by globally exchanging the two nonzero labels.
    if ports[start] < 0:
        return {p: -k % 3 for p, k in tile(tuple(-c for c in ports)).items()}
    words = {p: [0] * 4 for p in product(range(3), repeat=2)}
    route = (*ROUTE[start], (1, 1))
    words[route[0]][start] = 1
    for p, q in zip(route, route[1:]):
        i = DIR.index((q[0] - p[0], q[1] - p[1]))
        words[p][i] = -1
        words[q][(i + 2) % 4] = 1
    data = {}
    for (i, j), word in words.items():
        piece = rect(X[i+1] - X[i], X[j+1] - X[j], tuple(word))
        for (x, y), value in piece.items():
            assert data.setdefault((X[i] + x, X[j] + y), value) == value
    assert len(data) == 17 ** 2
    return data


def sign(x, y, z):
    if x == y or y == z or z == x:
        return 0
    return 1 if (y - x) % 3 == 1 else -1


def triangles(data, i, j):
    a, b = data[i, j], data[i+1, j]
    c, d = data[i+1, j+1], data[i, j+1]
    return sign(a, b, d), sign(c, d, b)


def hits(data):
    return [(i, j, o, s) for i, j in product(range(16), repeat=2)
            for o, s in enumerate(triangles(data, i, j)) if s]


def one(side, s):
    return tuple(s if i == side else 0 for i in range(4))


def masks():
    for side in range(4):
        d = tile(one(side, 1))
        yield tuple(sum(1 << (x + 17*y) for (x, y), c in d.items() if c == i)
                    for i in (1, 2))


def test():
    words = [p for p in product((-1, 0, 1), repeat=4)
             if sum(p) == 0 or sum(map(abs, p)) == 1]
    assert len(words) == 27
    for center in [False, True]:
        for p in words:
            data = tile(p, center)
            assert all(data[z] == c for z, c in boundary(16, 16, p).items())
            expected = []
            if sum(p):
                side = next(i for i in range(4) if p[i])
                site = (7, 5, 0) if center else (
                    (7, 0, 0), (15, 7, 1), (7, 15, 1), (0, 7, 0))[side]
                expected = [(*site, sum(p))]
            assert hits(data) == expected
        seams = 0
        for p, q in product(words, repeat=2):
            f, g = tile(p, center), tile(q, center)
            if p[R] == -q[L]:
                assert all(f[16, y] == g[0, y] for y in range(17))
                seams += 1
            if p[T] == -q[B]:
                assert all(f[x, 16] == g[x, 0] for x in range(17))
                seams += 1
        print('center', center, 'tiles', len(words), 'seams', seams)
    code = Path(__file__).with_name('Patch.lean').read_text()
    entries = re.findall(r'^def tile[0-3] : Patch := \((\d+), (\d+)\)$', code, re.M)
    assert [(int(a), int(b)) for a, b in entries] == list(masks())
    print('Lean label masks verified', len(entries) * 2)


if __name__ == '__main__':
    test()
