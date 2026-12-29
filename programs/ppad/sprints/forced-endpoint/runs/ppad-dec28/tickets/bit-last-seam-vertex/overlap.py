"""Simultaneous optional turns on the two sides of a common positive path."""
from tilt import Strip, span, first, pack, profile, left, shift, blank, inspect
from grid import less


class Choices(Strip):
    def __init__(self, a):
        super().__init__(a, 0, 2*a+1)
        self.g = (2*a-12)//7
        self.M = a-3
        self.hits = [0]*(self.M+1)
        self.rays = []
        for band, start in [(2, self.g-1), (0, 2*self.g-3)]:
            layers = range(start, self.M-5, 4)
            for u, d in enumerate(layers):
                self.rays.append((d, self.F+1+u if band else len(layers)-u, band))
        assert len(self.rays) >= self.g
        self.rays = self.rays[:self.g]  # keep only as many as the bound needs
        self.positive = self.cont = self.other = self.forced = self.killed = 0
        self.ban = [0]*(self.M+1)
        self.selected = None

    def envelope(self, turn, d, y):
        D, j, band = turn
        i = self.track[d]
        r = D+6-d
        k = (d+1)//2
        step = (D+7)//2-k
        A, T, P, N = -y, y-self.H, y-self.W-1+k, self.H-y-k
        def level(z, s):
            return 0 if y < z else s if y == z else 3
        v = self.b(d, y)-level(i, self.amp(d, 1, i))+level(j, self.amp(d, band, j))
        if band:
            return max(v, A, T-r, min(P-r+step, N-step))
        return min(v, max(A+r, T, min(P+step, N+r-step)))

    def reserve(self):
        slots = self.possibilities(1, self.M)
        slots[0] &= ~self.hits[0]
        assert self.W-slots[0].bit_count() <= self.cont
        E = self.left.ends() & slots[0]
        assert E
        self.left.block[self.W] |= span(self.a+1, self.F) & ~E
        self.path = self.left.path()
        self.track = self.route(1, slots, self.path[-1])
        used = set()
        for x, y, _ in self.log:
            if x < self.W:
                continue
            d = x-self.Z
            assert d < 0 or d > self.M or y != self.track[d]
            hits = []
            for choice in self.rays:
                D, j, band = choice
                if d < D:
                    hit = y == j
                elif d < D+6:
                    hit = (self.envelope(choice, d, y)-self.b(d, y)) % 3
                else:
                    hit = False
                if hit:
                    hits.append(choice)
            assert len(hits) <= 1
            used.update(hits)
        self.killed = len(used)
        assert self.killed <= self.cont+self.other < self.g
        self.selected = next(r for r in self.rays if r not in used)
        self.D, self.j, self.band = self.selected
        assert self.terminals().bit_count() >= self.g-self.other

    def possible_row(self, d):
        k = self.D-d if self.band else (self.D+1)//2-(d+1)//2
        return span(self.j, self.j+min(k, self.g-1))

    def terminals(self, save=None):
        m = 1 << self.j
        for d in reversed(range(self.D)):
            if self.band or d % 2 == 0:
                m |= m << 1
            m &= self.possible_row(d) & ~self.ban[d]
            if save is not None:
                save[d] = m
        return m

    def ret_path(self):
        memo = [0]*self.D+[1 << self.j]
        vals = [first(self.terminals(memo))]
        for d in range(1, self.D+1):
            y = vals[-1]
            if not (memo[d] >> y & 1):
                assert self.band or d % 2
                y -= 1
            assert memo[d] >> y & 1
            vals.append(y)
        return vals

    def active(self, x, y):
        d = x-self.Z
        if x < self.W:
            return left(self.a, x, y)-shift(self.a, x, y)*(self.path[x] == y)
        if d >= self.D+6:
            return self.default(x, y)
        if d >= self.D:
            return 2+self.envelope(self.selected, d, y)
        r = max(d, 0)
        v = 2+self.b(r, y)
        if y == self.track[r]:
            v -= self.amp(r, 1, y)
        elif self.possible_row(r) >> y & 1:
            self.ban[r] |= 1 << y
            if not self.terminals():
                assert r > 0
                self.forced += 1
                self.ban[r] ^= 1 << y
                v += self.amp(r, self.band, y)
        return v

    def default(self, x, y):
        if x <= self.W:
            return left(self.a, x, y)
        return 2+min(self.H-x, max(x-self.H, self.b(min(x-self.Z, self.M), y)))

    def read(self, x, y):
        assert len(self.log) < self.W+self.g-1
        assert 0 <= x <= self.H and 0 <= y <= self.H
        d = x-self.Z
        pl = 1 <= x <= self.W and self.F+1-x <= y <= self.F
        pr = 0 <= d <= self.M and span(*self.bands(d)[1]) >> y & 1
        if (self.selected is None and (pl or pr) and
                self.positive+self.cont == self.W-1 and self.other+self.cont < self.g):
            self.reserve()
        if self.selected is not None:
            val = self.active(x, y)
        elif pl:
            self.positive += 1
            assert self.positive < self.W
            val = self.left.read(x, y)
        else:
            val = self.default(x, y)
            if pr:
                self.cont += 1
                self.hits[d] |= 1 << y
            else:
                self.other += 1
                if self.W <= x <= self.Z+self.M:
                    self.ban[max(0, d)] |= 1 << y
        self.log.append((x, y, val % 3))
        return val % 3

    def check(self, background):
        a, W = self.a, self.W
        path = self.path or self.left.path()
        grid = [col.copy() for col in background]
        for x in range(1, W):
            y = path[x]
            c = left(a, x, y)
            grid[x][c] ^= 1 << y
            grid[x][(c-shift(a, x, y)) % 3] |= 1 << y
        if self.selected:
            js = self.ret_path()
            for d in range(self.D):
                for row, b, sign in [(self.track[d], 1, -1), (js[d], self.band, 1)]:
                    c = self.default(self.Z+d, row) % 3
                    grid[self.Z+d][c] ^= 1 << row
                    grid[self.Z+d][(c+sign*self.amp(d, b, row)) % 3] |= 1 << row
            for d in range(self.D, self.D+6):
                grid[self.Z+d] = pack(self.envelope(self.selected, d, y)
                                      for y in range(self.H+1))
            grid[W] = pack(profile(a, path[-1], js[0]))
        for side in [0, 1]:
            if side:
                grid[W] = pack(profile(a, path[-1]))
            if self.selected:
                idx = int(self.band == 0)
                expected = (W-1+side, js[0]-idx, idx, 1)
            elif not side or path[-1] == self.F:
                expected = (W-1+side, path[W-1+side]-1, 1, 1)
            else:
                expected = (W, path[-1], 0, 1)
            for x, y, c in self.log:
                assert grid[x][c] >> y & 1, (x, y, c)
            assert inspect(grid) == {expected}, expected


def reference(a):
    g = Choices(a)
    grid = list(blank(a))
    grid.append(pack(profile(a)))
    for d in range(g.M):
        grid.append(pack(g.word(d)))
    rim = g.word(g.M)
    lt, orig = less(rim, g.H), pack(rim)
    for x in range(g.Z+g.M, g.H+1):
        cap = g.H-x
        lo = lt[g.H+1-cap]
        hi = ((1 << (g.H+1))-1) ^ lt[g.H+2+cap]
        masks = [v & ~(lo | hi) for v in orig]
        masks[(2-cap) % 3] |= lo
        masks[(2+cap) % 3] |= hi
        grid.append(masks)
    return grid


def order(a, mode):
    s = Choices(a)
    g, W, F = s.g, s.W, s.F
    if mode in (1, 3):
        s.rays.sort(key=lambda u: u[2])
    if mode in (2, 3):
        for _, y, _ in s.rays[:g-1]:
            s.read(W+1, y)
    if mode in (4, 5):
        for d, j, band in s.rays[:g-1]:
            s.read(W+1+d+1, W-1 if band else a+2)
    if mode == 6:
        for k in range(g):
            s.read(W+2, a+1+k)
    if mode in (7, 8):
        for k in range(W-1):
            s.read(1+k, F-k+int(mode == 7 and k > 0))
    if mode == 9:
        for k in range(g-1):
            s.read(W+1, a+1+k)
    if mode == 10:
        for y in range(1, W+g):
            s.read(W-1, y)
    seed = 37
    while len(s.log) < W+g-1:
        if not s.selected:
            if s.positive+s.cont < W-1:
                x, y = W, F-s.positive
            else:
                x, y = 1, F
        else:
            p = len(s.log)-W-s.other
            lo = first(s.terminals())
            y = lo if mode % 2 else s.terminals().bit_length()-1
            x = W
            if mode in (7, 8):
                x, y = W+1+s.D-1-p//2, s.j+(p+1)//2
            elif mode == 11:
                x, y = W+1+seed % s.D, s.j+seed % g
        value = s.read(x, y)
        seed = (31*seed+7*x+y+value) % 16001
    return s


if __name__ == "__main__":
    turns = lower = off = killed = forced = grids = positions = 0
    for a in (288, 576):
        bg = reference(a)
        for mode in range(12):
            s = order(a, mode)
            s.check(bg)
            turns += s.selected is not None
            lower += bool(s.selected and s.band == 0)
            off += sum(x != s.W for x, y, v in s.log)
            killed += s.killed
            forced += s.forced
            grids += 2
            positions += 64*a*a
    print("turns, lower, off seam, ruled out, forced, grids, triangle positions",
          turns, lower, off, killed, forced, grids, positions)
