"""Local projection check and small full grids for the missing column datum."""
from collar import profile, left, shift, blank, inspect
from gap import suffix, pack, join
from rings import inc


def dist(x, y, z, w):
    return max(abs(x-z), abs(y-w), abs(x+y-z-w))


def rectangle(a, i, j):
    H, W, F = 4*a, 2*a, 3*a
    start = list(profile(a, i, j))
    p = list(profile(a, i))
    c = 3 if j <= a else 0
    mid = {}
    for x in range(W+1, H-1):
        m = H-x
        for y in range(a+1, F+1):
            mid[x, y] = min(m-3, max(-m, p[y]))+c
    fixed = [(W+1, y, z) for y, z in enumerate(start)]
    fixed.extend((x, y, v) for (x, y), v in mid.items()
                 if x == H-2 or y in (a+1, F))
    out = []
    for x in range(W+1, H+1):
        word = []
        for y in range(H+1):
            if (x, y) in mid:
                v = mid[x, y]
            else:
                v = max(-min(y, H-y, H-x), max(
                    z-dist(x, y, u, w) for u, w, z in fixed))
            word.append(v)
        if x == W+1:
            assert word == start
        assert word[0] == word[-1] == 0
        assert all(abs(k) <= H-x for k in word)
        out.append(pack(word))
    return out


def front(a, i, bg):
    grid = [c.copy() for c in bg]
    for x in range(1, 2*a):
        y = max(i, 3*a-x+1)
        v = left(a, x, y)
        grid[x][v] ^= 1 << y
        grid[x][(v-shift(a, x, y)) % 3] |= 1 << y
    return grid


def check(a, i, j, bg):
    H, W, X = 4*a, 2*a, 3*a-2
    start = list(profile(a, i, j))
    p = list(profile(a, i))
    v = suffix(a)
    known = [pack(start)]*(X-6-W)
    known.extend(join(a, X-6, start, v))
    known.extend(pack(min(H-x, max(x-H, z)) for z in v)
                 for x in range(X, H+1))
    assert len(known) == H-W
    h = v[i]
    for x in range(X-1, W, -1):
        col = known[x-W-1]
        z = next(k for k in range(3) if col[k] >> i & 1)
        h += inc((2+h) % 3, z)
    assert h == start[i] == p[i]+3*(j <= a)
    hidden = rectangle(a, i, j)
    for suffix_grid in [known, hidden]:
        for side in [0, 1]:
            grid = bg+[pack(p if side else start)]+suffix_grid
            assert inspect(grid) == {(W-1+side, j-(j <= a), int(j <= a), 1)}
    mask = (1 << (3*a+1))-(1 << (a+1))
    return tuple(tuple(c & mask for c in col) for col in hidden[:-2])


if __name__ == "__main__":
    a = 10
    count = 0
    base = list(blank(a))
    for i in [a+1, a+2, 2*a, 3*a-1, 3*a]:
        bg = front(a, i, base)
        patterns = set()
        for j in [*range(1, a+1), *range(3*a+1, 4*a)]:
            patterns.add(check(a, i, j, bg))
            count += 1
        assert len(patterns) == 1
    print("height pairs, full grids, triangle positions", count, count*4, count*128*a*a)
