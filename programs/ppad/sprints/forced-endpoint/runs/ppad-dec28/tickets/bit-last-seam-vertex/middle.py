"""The two permitted lifts of a horizontal interval and the central rectangle."""
from bisect import bisect
from itertools import permutations
from random import Random

from anchor import front, dist
from collar import profile, blank, inspect
from gap import pack


def limits(n, d):
    return -n+(n+d) % 3, n-(n-d) % 3


class Horizontal:
    def __init__(self, n, b):
        self.b = b
        self.s = [0, n]
        self.c = {0: b % 3, n: 0}
        self.lo, self.hi = limits(n, -b)

    def read(self, x):
        if x in self.c:
            return self.c[x]
        h = bisect(self.s, x)
        u, v = self.s[h-1:h+1]
        L, U = limits(v-u, self.c[v]-self.c[u])
        for c in range(3):
            l, r = limits(x-u, c-self.c[u])
            z, w = limits(v-x, self.c[v]-c)
            lo, hi = self.lo-L+l+z, self.hi-U+r+w
            lost = int((x-u) % 3 == (v-x) % 3 == 0 and self.c[u] != self.c[v])
            if (r-l+w-z)//3 == 2*(x-u)//3+2*(v-x)//3-lost:
                if lo <= -self.b-3 and hi >= -self.b:
                    self.lo, self.hi = lo, hi
                    self.s.insert(h, x)
                    self.c[x] = c
                    return c
        raise AssertionError((self.s, self.c, x))

    def lift(self, lower):
        val = self.b+3*lower
        add = -val-self.lo
        out = [val]
        for u, v in zip(self.s, self.s[1:]):
            l, r = limits(v-u, self.c[v]-self.c[u])
            step = l+min(add, r-l)
            add -= step-l
            for i in range(v-u):
                out.append(out[-1]+(1 if step > 0 else -1)*(i < abs(step)))
        assert out[-1] == add == 0
        assert all(out[x] % 3 == c for x, c in self.c.items())
        return out


def words():
    count = 0
    for a in (3, 6, 9):
        for b in (-1, -3):
            for order in permutations(range(1, a), a-2):
                game = Horizontal(a, b)
                for x in order:
                    game.read(x)
                game.lift(True)
                game.lift(False)
                count += 1
    rng = Random(71)
    for a in (288, 576):
        for b in (-1, -3):
            for k in range(16):
                game = Horizontal(a, b)
                order = list(range(1, a))
                if k:
                    rng.shuffle(order)
                for x in order[:-1]:
                    game.read(x)
                game.lift(True)
                game.lift(False)
                count += 1
    return count


def fill(a, i, j, game, single=None):
    W, F, H = 2*a, 3*a, 4*a
    l = list(profile(a, i, j))
    p = list(profile(a, i))
    lower = j <= a
    b = game.b
    path = game.lift(lower)
    fixed = [(W+1, y, val) for y, val in enumerate(l)]
    recorded = {}
    for x in range(W+2, H):
        for y in range(a+1, F+1):
            if single is not None and single != (x, y):
                continue
            if x < F:
                v = min(b+F-x, max(b+x-F, p[y]))+3*lower
            else:
                v = path[x-F]
            if single and v < a-3-dist(W+1, F+3, x, y):
                v += 3
            if single or y == a+1 or y == F:
                fixed.append((x, y, v))
            recorded[x, y] = v
    grid = []
    for x in range(W+1, H+1):
        col = []
        for y in range(H+1):
            if (x, y) in recorded:
                v = recorded[x, y]
            else:
                v = max(-min(y, H-y, H-x), max(
                    val-dist(x, y, u, z) for u, z, val in fixed))
            col.append(v)
        assert max(map(abs, col)) <= H-x
        assert col[0] == col[-1] == 0
        assert all(abs(u-v) <= 1 for u, v in zip(col, col[1:]))
        if x == W+1:
            assert col == l
        else:
            assert all(abs(u-v) <= 1 for u, v in zip(prev, col))
            assert all(abs(u-v) <= 1 for u, v in zip(prev[1:], col))
        grid.append(pack(col))
        prev = col
    return grid, {pt: v % 3 for pt, v in recorded.items()}


def grids():
    a = 12
    W, F, H = 2*a, 3*a, 4*a
    bg = list(blank(a))
    cases = 0
    for i in (a+1, a+2, a+3, W, F-1, F):
        left = front(a, i, bg)
        game = Horizontal(a, -3 if i <= a+2 else -1)
        for x in reversed(range(1, a-1)):
            game.read(x)
        same = None
        for j in (1, a, F+1, F+2, F+3, H-1):
            if i <= a+2 and j < F+3 and j > F:
                continue
            grid, rows = fill(a, i, j, game)
            compared = {k: v for k, v in rows.items()
                        if k[0] <= F or k[0]-F in game.c}
            assert same is None or same == compared
            same = compared
            for side in (0, 1):
                seam = pack(profile(a, i, None if side else j))
                assert inspect(left+[seam]+grid) == {
                    (W-1+side, j-(j <= a), int(j <= a), 1)}
                cases += 1
        if i <= a+2:
            for pt in [(W+2, F), (W+4, F), (F, F), (F+1, F-1), (H-1, a+2)]:
                g = Horizontal(a, -3)
                if pt[0] > F:
                    g.read(pt[0]-F)
                grid, rows = fill(a, i, F+2, g, pt)
                _, std = fill(a, i, F+3, g)
                assert rows[pt] == std[pt]
                for side in (0, 1):
                    seam = pack(profile(a, i, None if side else F+2))
                    assert inspect(left+[seam]+grid) == {(W-1+side, F+2, 0, 1)}
                    cases += 1
    return cases


if __name__ == "__main__":
    print("horizontal histories", words())
    print("completed small grids", grids())
