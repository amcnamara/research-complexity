"""Compare the complete unsigned face lists, parities and two fixed components."""
from itertools import product
from collections import defaultdict

from layout import S, tiles, first_square, face

L = 9
s = S*L


def segments(waypoints):
    current = waypoints[0]
    yield current
    for target in waypoints[1:]:
        x, y = current
        a, b = target
        assert (x == a) != (y == b)
        while (x, y) != target:
            x += (a > x)-(a < x)
            y += (b > y)-(b < y)
            yield x, y
        current = target


def board(red):
    a, b, c = (-3, 1), (-3, 4), (-3, 7)
    d, e = (2, 4), (2, 7)
    source = (-1, -L)
    runs = ([(source, (-1, -8), (0, -8), (0, 4), d),
             (b, (-2, 4), (-2, 1), a), (c, e)] if red else
            [(source, (-1, 1), a), (d, b), (e, c)])

    states = defaultdict(lambda: [0]*4)
    for run in runs:
        path = list(segments(run))
        for p, q in zip(path, path[1:]):
            direction = ((0, -1), (1, 0), (0, 1), (-1, 0)).index((q[0]-p[0], q[1]-p[1]))
            assert not states[p][direction] and not states[q][direction ^ 2]
            states[p][direction] = -1
            states[q][direction ^ 2] = 1

    grid = {}
    for x, y in product(range(-L, L), repeat=2):
        state = states[x, y]
        if (x, y) == source:
            assert state == [0, 0, -1, 0]
            data = {(i, j): first_square(i, j) for i, j in product(range(S+1), repeat=2)}
        else:
            assert state.count(1) <= 1 and state.count(-1) <= 1
            data = tiles["ordinary"](S, state)
            if (x, y) == (0, -L):
                for j in range(3):
                    data[0, j] = 1
        for (i, j), color in data.items():
            assert grid.setdefault((x*S+i, y*S+j), color) == color

    for t in (-7, 6):
        for i in range(2):
            address = (t*S+18+i, 4*S+18+i)
            assert grid[address] == 2
            grid[address] = i
    for i in range(-s, s+1):
        assert grid[i, -s] == {-1: 0, 0: 1}.get(i, 2)
        assert grid[-s, i] == grid[s, i] == grid[i, s] == 2

    words, ports = {}, {}
    for box, (x, y) in zip("XYUV", ((-s, -s), (0, -s), (-s, 0), (0, 0))):
        ring = tiles["rim"](x, y, s, s)
        flux = [grid[q]-grid[p] for p, q in zip(ring, ring[1:]+ring[:1])
                if {grid[p], grid[q]} == {0, 1}]
        ports[box] = len(flux)
        charge = sum(flux)
        count, signed = 0, 0
        for i, j in product(range(x, x+s), range(y, y+s)):
            a, b, c, d = grid[i, j], grid[i+1, j], grid[i+1, j+1], grid[i, j+1]
            for u, w in enumerate(((a, b, c), (a, c, d))):
                if face(w):
                    words[i, j, u] = w
                    signed += face(w)
                    count += 1
        assert signed == charge and len(flux) <= 3
        assert not count or abs(charge) == len(flux) > 0
        assert charge == dict(zip("XYUV", (0, 0, -1, 2) if red else (0, 0, 3, -2)))[box]
    return words, ports


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    (blue, p), (red, q) = board(False), board(True)
    assert blue.keys() == red.keys() and len(blue) == 9
    assert all(p[key] % 2 == q[key] % 2 for key in p)
    assert p["V"] == q["V"] == 2
    for t, u in product((-7, 6), (0, 1)):
        address = (t*S+18, 4*S+18, u)
        assert blue[address] == red[address] == ((0, 2, 1), (0, 1, 2))[u]
    print("identical addresses", len(blue), "changed words", sum(blue[a] != red[a] for a in blue))
    print("blue ports", p, "red ports", q)
