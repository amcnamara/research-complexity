"""Pairs at distance 2m+4, with disjoint routes forcing that distance."""
from itertools import product
from cone import inspect
from rings import inc


def face(a, b, c):
    return inc(a, b) if len({a, b, c}) == 3 else 0


def local():
    allowed = []
    for z, u, v in product(range(3), repeat=3):
        left = [face(0, z, 1), face(u, 1, z), face(1, u, 0), face(2, 0, u)]
        right = [face(z, 2, u), face(v, u, 2), face(u, v, 2),
                 face(1, 2, v), face(v, 0, 1)]
        if min(left+right) >= 0 and sum(left+right) <= 1:
            assert sum(left) == z and sum(right) == 1-z
            assert inc(0, z)+inc(z, 2) == 3*z-1
            allowed.append((z, u, v))
    assert allowed == [(0, 0, 0), (0, 0, 2), (1, 1, 1), (1, 2, 1)]


def admitted(H, m):
    W, Y = H//2, H-4
    shoulders = {(-1, 0): 0, (-1, 1): 1, (-1, 2): 0,
                 (0, 2): 2, (1, 2): 1, (2, 1): 0}
    marks = {(W+x, Y+y): c for (x, y), c in shoulders.items()}
    steps = set(range(0, m, 2)) | {m-1}
    for t in steps:
        marks[W+1, Y-t] = 2
    assert len(marks) == 7+m//2
    assert sum(x == W for x, y in marks) == 1
    return marks


def table(H, m, c):
    W, Y = H//2, H-4
    out = []
    interior = (1 << H)-2
    def bits(lo, hi):
        return (1 << (hi+1))-(1 << lo)
    for x in range(H+1):
        if x == 0:
            out.append([((1 << (H+1))-1) ^ 15, 15, 0])
            continue
        if x == H:
            out.append([0, 0, (1 << (H+1))-1])
            continue
        one = interior if x == H-1 else 2
        two = 0
        if x >= W+1:
            one |= 1 << (H-1)
        if x == W-1:
            one |= 1 << (Y+1)
        if x == W:
            two |= bits(Y+2, Y+3)
            if c:
                one |= bits(Y+1-m, Y+1)
        if x == W+1:
            one |= 1 << (Y+2)
            two |= bits(Y+1-m, Y)
            if c:
                one |= (1 << (Y-m)) | (1 << (Y+1))
        if x == W+2 and c:
            one |= bits(Y-m, Y)
        assert not (one & two) and (one | two) & ~interior == 0
        out.append([interior ^ one ^ two, one, two | 1 | (1 << H)])
    return out


def routes(H, m, marks):
    W, Y = H//2, H-4
    for y in range(Y, Y-m, -1):
        x = W+1
        if (x, y) in marks:
            a = b = (x, y)
        else:
            a, b = (x, y-1), (x, y+1)
        yield a, [(j, y) for j in range(W, -1, -1)]
        yield b, [(j, y) for j in range(W+2, H+1)]
    for j in (W+1, W+2):
        yield (W+1, Y-m+1), [(j, y) for y in range(Y-m, -1, -1)]


def case(H, m):
    W, Y = H//2, H-4
    marks = admitted(H, m)
    for y in range(1, H-1-len(marks)):
        marks[1, y] = int(y == 1)
    assert len(marks) == H-2
    right, left = [table(H, m, c) for c in (0, 1)]
    for columns in (right, left):
        assert all(columns[x][c] >> y & 1 for (x, y), c in marks.items())
    assert inspect(right) == {(W, Y+1, 1, 1)}
    assert inspect(left) == {(W-1, Y+1, 1, 1)}
    diff = [sum(a ^ b for a, b in zip(l, r))//2 for l, r in zip(left, right)]
    assert sum(d.bit_count() for d in diff) == 2*m+4
    seen = [0]*(H+1)
    count = 0
    for start, route in routes(H, m, marks):
        assert marks[start] == 2
        x, y = start
        n = 0
        for j, k in route:
            assert max(abs(x-j), abs(y-k), abs(x+y-j-k)) == 1
            assert k <= Y and not (seen[j] >> k & 1)
            seen[j] |= 1 << k
            n += (diff[j] >> k) & 1
            x, y = j, k
        assert n == 1 and (x == 0 or x == H or y == 0)
        count += 1
    assert count == 2*m+2
    assert all(diff[x] >> (Y+1) & 1 for x in (W, W+1))
    return count


if __name__ == "__main__":
    local()
    cases = paths = triangles = 0
    for height in (36, 1152, 2304):
        sizes = range(1, height-12) if height == 36 else (1, 2, height-14, height-13)
        for length in sizes:
            paths += case(height, length)
            cases += 1
            triangles += 4*height*height
    print("pairs, disjoint routes, triangles", cases, paths, triangles)
