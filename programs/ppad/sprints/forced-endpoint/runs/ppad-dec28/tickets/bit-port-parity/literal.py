"""Single-port replacement with prescribed southwest colour."""
from itertools import product

from layout import face, tiles

RING = ((1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1), (0, 0))
DELTA = ((0, -1), (1, 0), (0, 1), (-1, 0))


def side(p, q):
    return DELTA.index((q[0]-p[0], q[1]-p[1]))


def replace(s, outer, sign, color):
    last = 0 if (sign == 1) == (color == 0) else 3
    path = [RING[j % 8] for j in range(2*outer, 2*outer+(2*last-2*outer) % 8+1)]
    path.append((1, 1))
    data = {}
    z = s//3
    for p in product(range(3), repeat=2):
        state = [0]*4
        if p in path:
            i = path.index(p)
            state[side(p, path[i-1]) if i else outer] = sign
            if p != path[-1]:
                out = side(p, path[i+1])
                assert state[out] == 0
                state[out] = -sign
        for (x, y), v in tiles["ordinary"](z, state).items():
            assert data.setdefault((x+p[0]*z, y+p[1]*z), v) == v
    ring = tiles["rim"](0, 0, s, s)
    original = tiles["ordinary"](s, [int(i == outer)*sign for i in range(4)])
    assert all(data[p] == original[p] for p in ring)
    full = []
    for x, y in product(range(s), repeat=2):
        a, b, c, d = data[x, y], data[x+1, y], data[x+1, y+1], data[x, y+1]
        for word in ((a, b, c), (a, c, d)):
            if face(word):
                full.append((word[0], face(word)))
    assert full == [(color, sign)]
    return tuple(data[s if outer == 1 else 0, y] for y in range(s+1))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    sides = 0
    for s, color, sign in product((36, 72, 144, 288), (0, 1), (-1, 1)):
        labels = [replace(s, i, sign, color) for i in range(4)]
        expected = (2,)*(s//2-1) + (int(sign < 0), int(sign > 0)) + (2,)*(s//2)
        assert labels[1] == expected
        assert labels[3] == expected[:s//2-1] + expected[s//2-1:s//2+1][::-1] + expected[s//2+1:]
        sides += 4
    print("single-port replacements", sides)
