"""Six-layer schedules and two return speeds. Check the full signed grids."""
from random import Random
from split import Ranked, phase, span, first
from overlap import blank, pack, less, profile, left, shift, inspect


def drift(d):
    q, s = divmod(d, 6)
    k = (s+1)//2
    return 2*q+min(k, 2), 4*q+k


class Pace(Ranked):
    def __init__(self, a):
        super().__init__(a)
        self.T = (a-20)//5
        self.M = 6*self.T+11
        self.K, self.g = self.W-7, 3*self.T-19
        self.hits = [0]*(self.M+1)
        self.ban = [0]*(self.M+1)
        self.rays = []
        for t in range(2, self.T+1):
            for off in (0, 3):
                self.rays.append((6*t+off, self.F+6-t, 2))
            self.rays.append((6*t, self.T+1-t, 0))
        self.rays.sort(key=self.capacity, reverse=True)
        self.loss = self.charged = self.jump = 0
        self.status = set()

    @staticmethod
    def capacity(choice):
        D, _, band = choice
        return D-D//6 if band else D//2

    def b(self, d, y):
        u, v = drift(d)
        return max(-y, y-self.H, min(y-self.W-1+u, self.H-y-v))

    def amp(self, d, band, y):
        return 1+d % 2 if band else 2-d % 2

    def interval(self, d):
        return span(self.a+4-d//6, self.F-4-d//2)

    def slots(self):
        out = [0]*(self.M+1)
        for d in reversed(range(self.M+1)):
            s = self.interval(d)
            if d < self.M:
                b = out[d+1]
                s &= b if d % 6 == 4 else b | b << 1
            out[d] = s & ~self.hits[d]
            assert out[d]
        return out

    def envelope(self, choice, d, y):
        D, _, up = choice
        end = D+8
        r = end-d
        u, v = drift(d)
        p, q = drift(end)
        j = self.ray(choice, d)
        i = self.track[d]

        def pulse(site, band):
            return 0 if y < site else self.amp(d, band, site) if y == site else 3
        h = self.b(d, y)-pulse(i, 1)+pulse(j, up)
        if up:
            return max(h, -y, y-self.H-r, min(y-self.W-1+p-r, self.H-y-q))
        bound = max(-y+r, y-self.H, min(y-self.W-1+p, self.H-y-q+r))
        return min(h, bound)

    def possible_row(self, d):
        if self.band:
            return span(self.j+self.D//6-d//6, self.j+self.D-d)
        return span(self.j, self.j+self.D//2-(d+1)//2)

    def terminals(self, save=None):
        m = 1 << self.j
        for d in reversed(range(self.D)):
            if self.band and d % 6 == 5:
                m <<= 1
            elif self.band or d % 2 == 0:
                m |= m << 1
            assert m & ~self.possible_row(d) == 0
            m &= ~self.ban[d]
            if save is not None:
                save[d] = m
        return m

    def ret_path(self):
        memo = [0]*self.D+[1 << self.j]
        out = [first(self.terminals(memo))]
        for d in range(1, self.D+1):
            y = out[-1]
            if (self.band and d % 6 == 0) or not (memo[d] >> y) & 1:
                assert self.band or d % 2
                y -= 1
            assert memo[d] >> y & 1
            out.append(y)
        return out

    def commit(self, d0, y0, right):
        slots = self.slots()
        E = self.left.ends() & slots[0]
        assert E
        self.left.block[self.W] |= span(self.a+1, self.F) & ~E
        self.path = self.left.path()
        self.track = self.route(1, slots, self.path[-1])
        assert all(self.track[d] == self.track[d+1] for d in range(4, self.M, 6))
        used = {}
        for x, y, _ in self.log:
            if x < self.W:
                continue
            d = x-self.Z
            assert d < 0 or d > self.M or y != self.track[d]
            hits = []
            for r in self.rays:
                if d < r[0]:
                    hit = y == self.ray(r, d)
                elif d < r[0]+8:
                    hit = (self.envelope(r, d, y)-self.b(d, y)) % 3
                else:
                    hit = False
                if hit:
                    hits.append(r)
            assert len(hits) <= 1
            if hits:
                used[hits[0]] = (d, y)
        self.killed = len(used)
        self.selected = next(r for r in self.rays if r not in used)
        self.rank = self.rays.index(self.selected)
        self.D, self.j, self.band = self.selected
        for r in self.rays[:self.rank]:
            d, y = used[r]
            if 0 <= d <= self.M and self.hits[d] >> y & 1:
                assert r[0] < d < r[0]+8
                assert (y > self.track[d]) == bool(r[2])
                self.charged += 1
            else:
                assert d >= self.D or not self.possible_row(max(0, d)) >> y & 1
        if right:
            old = self.hits[d0]
            self.hits[d0] |= 1 << y0
        new = self.slots()
        self.status = {phase(s, i) for s, i in zip(new, self.track)}
        if right:
            self.hits[d0] = old
        deficit = self.K-new[0].bit_count()
        assert deficit <= self.cont+int(right)-self.charged+22
        self.jump = deficit-self.loss
        assert self.capacity(self.selected)+1+self.rank >= self.g+22
        assert self.terminals().bit_count() >= self.K+self.g-1-len(self.log)

    def active(self, x, y):
        d = x-self.Z
        if d >= self.D:
            if d < self.D+8:
                return 2+self.envelope(self.selected, d, y)
            return self.default(x, y)
        return super().active(x, y)

    def read(self, x, y):
        assert len(self.log) < self.K+self.g-1
        assert 0 <= x <= self.H and 0 <= y <= self.H
        d = x-self.Z
        pl = 1 <= x <= self.W and self.F+1-x <= y <= self.F
        pr = 0 <= d <= self.M and self.interval(d) >> y & 1
        if self.selected is None and self.other+self.cont < self.g and (pr or pl):
            updated = self.loss
            if pr:
                old = self.hits[d]
                self.hits[d] |= 1 << y
                updated = self.K-self.slots()[0].bit_count()
                self.hits[d] = old
                assert self.loss <= updated <= self.cont+1
            if self.positive+pl+updated >= self.K:
                self.commit(d, y, pr)
            else:
                self.loss = updated
        if self.selected is not None:
            val = self.active(x, y)
        elif pl:
            self.positive += 1
            assert self.positive < self.K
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

    def check(self, bg):
        W = self.W
        path = self.path or self.left.path()
        grid = [col.copy() for col in bg]
        for x in range(1, W):
            y = path[x]
            c = left(self.a, x, y)
            grid[x][c] ^= 1 << y
            grid[x][(c-shift(self.a, x, y)) % 3] |= 1 << y
        if self.selected:
            js = self.ret_path()
            for d in range(self.D):
                for y, b, sign in [(self.track[d], 1, -1), (js[d], self.band, 1)]:
                    c = self.default(self.Z+d, y) % 3
                    grid[self.Z+d][c] ^= 1 << y
                    grid[self.Z+d][(c+sign*self.amp(d, b, y)) % 3] |= 1 << y
            for d in range(self.D, self.D+8):
                grid[self.Z+d] = pack(self.envelope(self.selected, d, y)
                                      for y in range(self.H+1))
            grid[W] = pack(profile(self.a, path[-1], js[0]))
        for side in (0, 1):
            if side:
                grid[W] = pack(profile(self.a, path[-1]))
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


def base(a):
    s = Pace(a)
    grid = list(blank(a)) + [pack(profile(a))]
    for d in range(s.M):
        word = s.word(d)
        assert max(map(abs, word)) <= s.H-s.Z-d-3
        grid.append(pack(word))
    rim = s.word(s.M)
    table, orig = less(rim, s.H), pack(rim)
    for x in range(s.Z+s.M, s.H+1):
        m = s.H-x
        lo = table[s.H+1-m]
        hi = ((1 << (s.H+1))-1) ^ table[s.H+2+m]
        col = [v & ~(lo | hi) for v in orig]
        col[(2-m) % 3] |= lo
        col[(2+m) % 3] |= hi
        grid.append(col)
    return grid


def play(a, mode):
    s = Pace(a)
    F, W, A, g = s.F, s.W, s.Z, s.g
    rng = Random(71*mode+a)
    if mode < 7:
        if mode < 4:
            for y in range(a+4, F-3):
                if y != W:
                    s.read(W, y)
        for D, j, up in s.rays[:g-1]:
            if mode in (0, 4):
                s.read(W, j+D if up else j)
            elif mode == 1 or mode in (5, 6) and up:
                d = rng.randrange(D)
                s.read(A+d, j+D-d if up else j)
            else:
                s.read(A+D+(5 if up else 4),
                       F-D//2-12 if up else a+9-D//6)
    if mode in (7, 8, 9):
        d = 6*(s.T//3)
        l, h = a+4-d//6, F-4-d//2
        p = [a+4, h-d//3, W-d//3][mode-7]
        lo, hi = max(l, p-d//2-5), min(h, p+d//2+5)
        for y in range(lo, hi+1):
            if y != p:
                s.read(A+d, y)
        keep = [a+4, F-4, W][mode-7]
        for y in range(a+4, F-3):
            if y != keep and s.positive < s.K-s.loss-1:
                s.read(W, y)
        s.read(A+d, p)
        assert s.jump > 1
    if mode == 10:
        for _ in range(g):
            s.read(A+rng.randrange(s.M), rng.randint(1, s.H))
    if mode == 11:
        for k in range(g-1):
            s.read(A, F-4-k)
    if mode in (12, 13, 14):
        for y in range(a+4, F-3):
            if y != [a+4, F-4, W][mode-12]:
                s.read(W, y)
    if mode == 15:
        for k in range(s.K+g-1):
            s.read(W-1, k+1)
    seed = 93
    while len(s.log) < s.K+g-1:
        if not s.selected:
            if s.positive+s.loss < s.K-1:
                x, y = W, F-4-s.positive
            else:
                x, y = 1, F
        elif mode in (3, 7, 8, 9, 11, 12):
            x = A+seed % s.D
            row = s.possible_row(x-A)
            y = first(row)+seed % row.bit_count()
        else:
            terminals = s.terminals()
            x, y = W, first(terminals) if mode % 2 else terminals.bit_length()-1
        v = s.read(x, y)
        seed = (31*seed+7*x+y+v) % 16001
    return s


if __name__ == "__main__":
    turns = lower = off = kill = charge = moves = 0
    for a in (288, 576):
        bg = base(a)
        for mode in range(16):
            s = play(a, mode)
            s.check(bg)
            turns += s.selected is not None
            lower += bool(s.selected and s.band == 0)
            off += sum(x != s.W for x, y, z in s.log)
            kill += s.killed
            charge += s.charged
            moves = max(moves, s.jump)
            print(a, mode, s.selected, getattr(s, "rank", None),
                  s.charged, s.jump, sorted(s.status))
    print("turns, lower, off seam, killed, charged, largest jump",
          turns, lower, off, kill, charge, moves)
