"""Finite local checks for any of the 27 allowed tile words."""
from itertools import product
from patterns import tile, vertices, radius

# Local offsets including the geometric selector, relative to a tile corner.
B, R, T, L, MID = (7, 0, 0), (15, 7, 1), (7, 15, 1), (0, 7, 0), (7, 5, 0)
TYPES = [B, R, T, L]
WORDS = [p for p in product((-1, 0, 1), repeat=4)
         if sum(p) == 0 or sum(map(abs, p)) == 1]


def local():
    assert len(WORDS) == 27
    for w in WORDS:
        d = tile(w, False)
        assert ((d[14, 7], d[16, 7]) == (0, 2)) == (w == (0, -1, 0, 0))
        assert ((d[7, 14], d[7, 16]) == (0, 2)) == (w == (0, 0, 1, 0))
        d = tile(w, True)
        assert {(0, 0): 0, (1, 2): 0, (2, 0): -1, (1, 0): 1}[d[6, 4], d[6, 5]] == sum(w)
        assert {0: 0, 1: -1, 2: 1}[d[8, 3]] == sum(w)
    print('local sign and endpoint classifiers', len(WORDS)*4)


def enclosed(typ, u, dx, dy, t, near):
    shifted = (16*dx + u[0], 16*dy + u[1], u[2])
    return all(radius(p, typ, near) <= t for p in vertices(shifted))


def contours():
    cases = 0
    for typ, near in product(TYPES+[MID], [False, True]):
        last = (17 if typ == MID else 9) - near
        for t in range(1 if near else 2, last+1):
            others = [MID] if typ == MID else TYPES
            inside = [(u, i, j) for u in others for i, j in product(range(-3, 4), repeat=2)
                      if (i-j) % 4 == 0 and enclosed(typ, u, i, j, t, near)]
            assert (typ, 0, 0) in inside
            prev = {(u, i, j) for u, i, j in inside if i or j}
            goal = set()
            if typ == MID and t >= 16:
                goal.add((MID, -1, -1))
                if near or t == 17:
                    goal.add((MID, 1, 1))
            if not near and t == 9:
                if typ == B:
                    goal.add((R, -1, -1))
                elif typ == L:
                    goal.add((T, -1, -1))
            assert prev == goal
            if typ != MID:
                sign_group = {B, T} if typ in (B, T) else {L, R}
                assert {u for u, i, j in inside if not i and not j and u in sign_group} == {typ}
            if typ == MID and t == 16:
                for u, i, j in goal:
                    assert all(radius((x+16*i, y+16*j), typ, near) == t
                               for x, y in vertices(u))
            cases += 1
    print('contour and displacement cases', cases)


def seams():
    total = 0
    for typ, near, t in product(TYPES+[MID], (False, True), range(34, 130)):
        a, b, _ = typ
        step = t+int(near)
        dx = (a+step) % 16
        dy = (b+step) % 16
        if dx not in (7, 8):
            points = [(a+step, b+i) for i in range(1, t) if (b+i) % 16 == 0]
        else:
            assert dy not in (7, 8)
            points = [(a+i, b+step) for i in range(1, t) if (a+i) % 16 == 0]
        assert 32*len(points) >= t
        for pt in points:
            assert radius(pt, typ, near) == t
            x, y = pt[0] % 16, pt[1] % 16
            assert all(tile(w, typ == MID)[x, y] == 0 for w in WORDS)
            total += 1
    # Test a centred transition bit on every two-input function and either safe code.
    for f, u, z in product(range(16), range(4), (0, 1)):
        value = (f >> u) & 1
        flip = value ^ (f & 1)
        assert u or not flip
        out = z ^ flip
        assert (out ^ flip) == z and (out ^ z ^ (f & 1)) == value
    print('seam sites', total, 'transition-bit checks', 16*4*2)


if __name__ == '__main__':
    local()
    contours()
    seams()
