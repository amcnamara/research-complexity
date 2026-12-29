"""A moving tent in the right strip. Test forced switches through the last probe."""
from collar import Paths, blank, left, shift, profile, inspect
from gap import pack


def span(lo, hi):
    return (1 << (hi+1)) - (1 << lo)


def first(m):
    assert m
    return (m & -m).bit_length()-1


class Strip:
    def __init__(self, a, q, start):
        self.a, self.W, self.F, self.H = a, 2*a, 3*a, 4*a
        self.Z, self.M, self.q = start, 24*(q+1), q
        assert self.Z >= self.W+1 and self.Z+self.M <= self.F-2
        self.left = Paths(a)
        self.qleft = 0
        self.fixed = {}
        self.hits = [0]*(self.M+1)
        self.log = []
        self.seam = 0
        self.reads = self.replacements = self.skips = 0
        self.path = self.track = None
        self.end = self.upper = None
        self.cache = {}

    def bands(self, d):
        k = (d+1)//2
        return ((1, self.a-(k+1)//2),
                (self.a+1-k//2, self.F-k),
                (self.F+1-k, self.H-1-k//2))

    def b(self, d, y):
        k = (d+1)//2
        return max(-y, y-self.H, min(y-self.W-1+k, self.H-y-k))

    def amp(self, d, band, y):
        val = self.b(d, y)
        if val == self.b(d, y-1):
            return 1
        if val == self.b(d, y+1):
            return 2
        return 2-d%2 if band == 0 else 1+d%2

    def possibilities(self, band, m):
        slots = [0]*(m+1)
        for d in reversed(range(m+1)):
            S = span(*self.bands(d)[band])
            if d < m:
                after = slots[d+1]
                S &= after if band == 0 and d % 2 else after | (after << 1)
            if d:
                S &= ~self.hits[d]
            assert S
            slots[d] = S
        return slots

    def route(self, band, slots, y):
        out = [y]
        for d in range(1, len(slots)):
            if not (slots[d] >> y & 1):
                assert band or d % 2
                y -= 1
            assert slots[d] >> y & 1
            out.append(y)
        return out

    def word(self, d, j=None):
        key = (d, j)
        if key not in self.cache:
            vals = [self.b(d, y) for y in range(self.H+1)]
            if j is not None:
                i = self.track[d]
                band = 0 if j < i else 2
                vals[i] -= self.amp(d, 1, i)
                vals[j] += self.amp(d, band, j)
                for y in range(i+1, self.H+1):
                    vals[y] -= 3
                for y in range(j+1, self.H+1):
                    vals[y] += 3
            assert vals[0] == vals[-1] == 0
            assert max(map(abs, vals)) <= self.a+2
            assert all(abs(l-r) <= 1 for l, r in zip(vals, vals[1:]))
            self.cache[key] = vals
        return self.cache[key]

    def clean(self, upper):
        d = upper-12
        while any(self.hits[d+1:d+12]):
            d -= 12
            self.skips += 1
        assert d >= 0
        return d

    def join(self, d, l, r):
        a, b = self.word(d, l), self.word(d+12, r)
        for t in range(13):
            vals = [max(-min(y, self.H-y, self.H-self.Z-d-t),
                        max(a[y:y+t+1])-t,
                        max(b[max(0, y+t-12):y+1])-(12-t))
                    for y in range(self.H+1)]
            assert t or vals == a
            assert t < 12 or vals == b
            if t < 12:
                self.fixed[d+t] = vals

    def fresh(self, exclude):
        used = 1 << exclude
        for hits in self.hits:
            used |= hits
        return first(span(self.F+1, self.bands(self.M)[2][1]) & ~used)

    def change(self, exclude):
        d = self.clean(self.end)
        assert d >= 12
        j = self.fresh(exclude)
        self.join(d, j, self.upper)
        for r in range(d+12, self.end):
            self.fixed[r] = self.word(r, self.upper)
        self.end, self.upper = d, j

    def activate(self, y):
        slots = self.possibilities(1, self.M)
        E = self.left.ends() & slots[0]
        assert E
        self.left.block[self.W] |= span(self.a+1, self.F) & ~E
        self.path = self.left.path()
        self.track = self.route(1, slots, self.path[-1])
        self.end = self.M
        self.change(y)

    def read(self, x, y):
        assert 0 <= x <= self.H and 0 <= y <= self.H
        assert len(self.log) < self.H-2
        d = x-self.Z
        if 0 < d < self.M:
            self.reads += 1
            assert self.reads <= self.q
        r = min(x, self.W)
        if d <= 0:
            pos = bool(r and self.F+1-r <= y <= self.F)
        elif d < self.M:
            l, h = self.bands(d)[1]
            pos = l <= y <= h
        else:
            pos = False
        if self.path is None and pos:
            self.qleft += 1
            if self.qleft == self.W:
                self.activate(y)
        if d >= self.M:
            val = 2+min(self.H-x, max(x-self.H, self.b(self.M, y)))
        elif d <= 0:
            if x >= self.W and not pos:
                self.seam |= 1 << y
            if self.path is None:
                val = self.left.read(r, y)
            else:
                val = left(self.a, r, y)
                if y == self.path[r]:
                    val -= shift(self.a, r, y)
        else:
            if self.path is None:
                val = 2+self.b(d, y)
            else:
                if d < self.end and y == self.upper:
                    self.replacements += 1
                    self.change(y)
                if d >= self.end:
                    val = 2+(self.fixed[d] if d in self.fixed else self.word(d))[y]
                elif y == self.track[d]:
                    val = 2+self.b(d, y)-self.amp(d, 1, y)
                else:
                    assert y != self.upper
                    val = 2+self.b(d, y)
            self.hits[d] |= 1 << y
        self.log.append((x, y, val % 3))
        return val % 3

    def complete(self, bg, prefer):
        a, W, H = self.a, self.W, self.H
        j = None
        if self.path is None:
            path = self.left.path()
            word = list(profile(a))
        else:
            path = self.path
            d = self.clean(self.end)
            for band in [prefer, 2-prefer]:
                slots = self.possibilities(band, d)
                if slots[0] & ~self.seam:
                    j = first(slots[0] & ~self.seam)
                    break
            assert j is not None
            ret = self.route(band, slots, j)
            self.join(d, ret[-1], self.upper)
            for r in range(d):
                self.fixed[r] = self.word(r, ret[r])
            for r in range(d+12, self.end):
                self.fixed[r] = self.word(r, self.upper)
            word = self.fixed[0]
            assert word == list(profile(a, path[-1], j))
        grid = [col.copy() for col in bg] + [pack(word)]*(self.Z-W+1)
        for x in range(1, W):
            y = path[x]
            base = left(a, x, y)
            grid[x][base] ^= 1 << y
            grid[x][(base-shift(a, x, y)) % 3] |= 1 << y
        for d in range(1, self.M):
            grid.append(pack(self.fixed[d] if d in self.fixed else self.word(d)))
        from grid import less
        rim = self.word(self.M)
        lt = less(rim, H)
        mask = (1 << (H+1))-1
        original = pack(rim)
        for x in range(self.Z+self.M, H+1):
            cap = H-x
            low = lt[H+1-cap]
            high = mask ^ lt[H+2+cap]
            col = [m & ~(low | high) for m in original]
            col[(2-cap) % 3] |= low
            col[(2+cap) % 3] |= high
            grid.append(col)
        assert len(grid) == H+1
        for side in (0, 1):
            if side:
                grid[W] = pack(profile(a, path[-1]))
            if j is not None:
                f = (W-1+side, j-1, 1, 1) if j <= a else (W-1+side, j, 0, 1)
            elif not side or path[-1] == self.F:
                f = (W-1+side, path[W-1+side]-1, 1, 1)
            else:
                f = (W, path[-1], 0, 1)
            for x, y, c in self.log:
                assert grid[x][c] >> y & 1, (x, y, c)
            assert inspect(grid) == {f}, f
        return j


def play(a, mode):
    q = (a-3)//24-1
    W, F, H = 2*a, 3*a, 4*a
    Z = W+1 if mode % 2 else F-2-24*(q+1)
    g = Strip(a, q, Z)
    lower, upper = list(range(1, a+1)), list(range(F+1, H))
    pos = list(range(a+1, F+1))
    neg = (lower+upper) if mode % 2 else (upper+lower)
    if mode in (0, 1):
        for i in range(q):
            g.read(Z+1, a+1+i)
        for y in pos[q:]:
            g.read(W, y)
    elif mode in (2, 3):
        for i in range(q):
            g.read(Z+g.M-1-12*i, F+1)
        for y in reversed(pos):
            g.read(W, y)
    elif mode in (4, 5):
        for y in pos:
            g.read(Z, y)
        for _ in range(q):
            x = Z+1 if mode == 4 else Z+g.end-1
            g.read(x, g.upper)
    elif mode in (6, 7):
        for k in range(1, W):
            g.read(k+1, F-k+(mode % 2))
        g.read(1, F)
        for i in range(q):
            g.read(Z+1, neg[i])
        neg = neg[q:]
    elif mode in (10, 11):
        for y in pos[:-1]:
            g.read(W, y)
        g.read(Z+g.M-1, g.bands(g.M-1)[1][1])
        for k in range(q-1):
            if k % 2:
                g.read(Z+1, g.upper)
            else:
                g.read(Z+g.end-6, W)
    elif mode == 8:
        for x in range(H-2):
            g.read(x % (W-1)+1, F-x % W)
    else:
        for y in neg:
            g.read(Z, y)
        for y in pos[:-1]:
            g.read(W, y)
    for y in neg:
        if len(g.log) == H-2:
            break
        g.read(W, y)
    assert len(g.log) == H-2
    return g


def local():
    # Test all starting sites, legal steps and edge offsets. In this small
    # control both right-hand valleys pass through each parity many times.
    g = Strip(72, 1, 145)
    count = 0
    for d in range(g.M):
        for c in range(3):
            sign = -1 if c == 1 else 1
            for i in range(g.bands(d)[c][0], g.bands(d)[c][1]+1):
                k = g.amp(d, c, i)
                for j in (i, i-1):
                    l, h = g.bands(d+1)[c]
                    if not l <= j <= h or (c == 0 and d % 2 and j < i):
                        continue
                    t = g.amp(d+1, c, j)

                    def lookup(x, y, z, m):
                        return g.b(x, y)+sign*(0 if y < z else m if y == z else 3)

                    for y in range(i-1, i+2):
                        s = lookup(d, y, i, k)
                        assert abs(s-lookup(d, y+1, i, k)) <= 1
                        for r in (y, y-1):
                            assert abs(s-lookup(d+1, r, j, t)) <= 1
                    count += 1
    print("single path transitions", count)


if __name__ == "__main__":
    local()
    turns = lower = changes = skips = grids = visits = off = inner = 0
    for a in (288, 576):
        bg = list(blank(a))
        for mode in range(12):
            g = play(a, mode)
            j = g.complete(bg, (mode % 2)*2)
            turns += j is not None
            lower += j is not None and j <= a
            changes += g.replacements
            skips += g.skips
            off += sum(x != g.W for x, y, _ in g.log)
            inner += g.reads
            grids += 2
            visits += 64*a*a
    print("turns, lower, replacements, skips, grids, positions, off seam, inner",
          turns, lower, changes, skips, grids, visits, off, inner)
