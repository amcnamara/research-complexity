"""Last-probe transcripts with an unrestricted left half and a right collar."""
from cone import inspect

def b(a, y):
    return min(4*a-y, max(-y, y-2*a-1))


def clearance(a, y):
    if y <= a or y > 3*a:
        return min(y, 4*a-y)
    if y in (a+1, 3*a):
        return a + int(y == a+1)
    return abs(b(a, y))+3


def left(a, x, y):
    if x == 0:
        return int(y <= 3)
    r = min(x, y, 4*a-y)
    return (2+min(r, max(-r, y+(x+1)//2-3*a-1))) % 3


def shift(a, x, y):
    return 2 if x == 2*a and y == 3*a else 1+x%2


def profile(a, i=None, j=None):
    for y in range(4*a+1):
        v = b(a, y)
        if i is not None and y >= i:
            v -= shift(a, 2*a, i) if y == i else 3
        if j is not None and y >= j:
            v += (2 if j <= a else 1) if y == j else 3
        yield v


def taper(a, word):
    H = 4*a
    masks = [0]*3
    hi = [0]*(2*a+1)
    lo = [0]*(2*a+1)
    for y, h in enumerate(word):
        masks[(2+h) % 3] |= 1 << y
        assert abs(h) <= clearance(a, y) <= a+2
        (hi if h > 0 else lo)[abs(h)] |= 1 << y
    assert word[0] == word[-1] == 0
    assert all(abs(l-r) <= 1 for l, r in zip(word, word[1:]))
    top = bottom = 0
    for cap in reversed(range(2*a+1)):
        col = [val & ~(top | bottom) for val in masks]
        col[(2+cap) % 3] |= top
        col[(2-cap) % 3] |= bottom
        assert sum(col) == (1 << (H+1))-1
        yield col
        top |= hi[cap]
        bottom |= lo[cap]


def blank(a):
    for x in range(2*a):
        col = [0]*3
        for y in range(4*a+1):
            col[left(a, x, y)] |= 1 << y
        yield col


class Paths:
    def __init__(self, a):
        self.a, self.W, self.F = a, 2*a, 3*a
        self.block = [0]*(self.W+1)
        self.neg = set(range(1, a+1)) | set(range(self.F+1, 4*a))
        self.log = []
        self.lock = None
        self.count = 0
        self.trigger = None

    def ends(self):
        m = 1 << self.F
        for x in range(2, self.W+1):
            m = (m | (m >> 1)) & ~self.block[x]
        return m & ~self.block[1] if self.block[1] else m

    def path(self):
        yes = [0]*(self.W+1)
        yes[self.W] = self.ends()
        for x in reversed(range(1, self.W)):
            yes[x] = (yes[x+1] | (yes[x+1] << 1)) & ~self.block[x]
        walk = [None, self.F]
        for x in range(2, self.W+1):
            y = walk[-1]
            walk.append(y if yes[x] >> y & 1 else y-1)
            assert yes[x] >> walk[x] & 1
        return walk

    def read(self, x, y):
        a, W, F = self.a, self.W, self.F
        assert 0 <= y <= 4*a and 0 <= x <= 4*a
        assert x <= W or 4*a-x >= clearance(a, y) or x == 4*a
        assert len(self.log) < 4*a-2
        if x == 4*a:
            self.log.append((x, y, 2))
            return 2
        d = min(W, x)
        c = left(a, d, y)
        if d and F+1-d <= y <= F:
            if self.lock is None:
                self.count += 1
                sites = self.ends()
                assert sites.bit_count() >= W-self.count+1
                if sites.bit_count() == 1:
                    self.lock = self.path()
                    self.trigger = (x, y)
                else:
                    if d > 1:
                        self.block[d] |= 1 << y
                    if d == 1 or not self.ends():
                        assert d < W
                        if d > 1:
                            self.block[d] ^= 1 << y
                        c -= shift(a, d, y)
            if self.lock and self.lock[d] == y:
                c -= shift(a, d, y)
        elif d == W:
            self.neg.discard(y)
        self.log.append((x, y, c % 3))
        assert not self.lock or self.neg
        return c % 3

    def check(self, background, choice=0):
        a, W = self.a, self.W
        path = self.lock or self.path()
        i = path[-1]
        j = sorted(self.neg)[choice] if self.lock else None
        base = list(profile(a, i, j) if self.lock else profile(a))
        p = list(profile(a, i))
        common = [z.copy() for z in background] + list(taper(a, base))
        for x in range(1, W):
            y = path[x]
            c = left(a, x, y)
            common[x][c] ^= 1 << y
            common[x][(c-shift(a, x, y)) % 3] |= 1 << y
        for side in (0, 1):
            test = common.copy()
            if side:
                col = [0]*3
                for y, h in enumerate(p):
                    col[(2+h) % 3] |= 1 << y
                test[W] = col
            if self.lock:
                f = (W-1+side, j-1, 1, 1) if j <= a else (W-1+side, j, 0, 1)
            elif not side or i == self.F:
                f = (W-1+side, path[W-1+side]-1, 1, 1)
            else:
                f = (W, i, 0, 1)
            for x, y, c in self.log:
                assert test[x][c] >> y & 1
            assert inspect(test) == {f}, (i, j, f, inspect(test))


def transcript(a, mode):
    game = Paths(a)
    F, W = game.F, game.W
    p = list(range(a+1, F+1))
    n = sorted(game.neg)
    seed = 0
    for k in range(4*a-2):
        if mode == 0:
            x, y = k+1, 2*a
            if x > W and 4*a-x < clearance(a, y):
                y = 4*a-x
        elif mode == 1:
            x, y = W-1, 1+k
        elif mode == 2:
            x, y = (W, n[k]) if k < W-1 else (W, p[k-W+1])
        elif mode == 3:
            y = p[k] if k < W else n[k-W]
            x = 4*a-clearance(a, y)
        elif mode == 4:
            y = p[-1-k] if k < W else n[-1-(k-W)]
            x = W
        elif mode in (5, 6):
            x, y = ((2+k, F-k-int(mode == 5)) if k < W-1 else
                    ((1, F) if k == W-1 else (W+1, n[k-W])))
        elif mode == 7:
            y = p[k] if k < W else n[k-W]
            x = W+1
        elif mode == 8:
            if k < W-1:
                x, y = k+1, p[W-1-k]
            else:
                x, y = 1+seed % (W-1), 1+seed % (4*a-1)
        else:
            y = 1+seed % (4*a-1)
            x = seed % (4*a-clearance(a, y)+1)
        c = game.read(x, y)
        seed = (71*seed + 17*x + 31*y + c + 43) % 999983
    return game


if __name__ == "__main__":
    turns = total = off = right = visits = 0
    for a in (288, 576):
        bg = list(blank(a))
        for mode in range(10):
            t = transcript(a, mode)
            t.check(bg)
            turns += t.lock is not None
            total += 2
            off += sum(x != t.W for x, y, c in t.log)
            right += sum(x > t.W for x, y, c in t.log)
            visits += 64*a*a
    print("turns, grids, triangle positions, off seam, right of seam",
          turns, total, visits, off, right)
    a = 10
    bg = list(blank(a))
    count = 0
    for i in range(a+1, 3*a+1):
        for k in [i, i+1]:
            if not a+2 <= k <= 3*a:
                continue
            t = Paths(a)
            t.lock = [None] + [max(3*a+1-x, k) for x in range(1, 2*a)] + [i]
            for m in range(len(t.neg)):
                t.check(bg, m)
                count += 1
    print("small controls with every last step and return row", count)
