"""Upper rays descending through a turn and the depth cost of middle calls."""
from overlap import Choices, span, first, pack, profile, blank, less
from random import Random


class Ranked(Choices):
    def __init__(self, a):
        super().__init__(a)
        self.T = (a-9)//4
        self.M = 4*self.T+6
        self.g = 11*self.T//7
        self.rays = []
        self.cost = 0
        self.by_layer = [0]*(self.M+1)
        for t in range(2, self.T+1):
            self.rays += [(4*t, self.F+1, 2), (4*t, self.T+1-t, 0)]
        self.rays.sort(key=self.capacity, reverse=True)
        assert len(self.rays) >= self.g

    @staticmethod
    def capacity(choice):
        D, _, b = choice
        return D if b else D//2

    @staticmethod
    def ray(choice, d):
        D, j, b = choice
        return j+(D-max(0, d) if b else 0)

    def envelope(self, choice, d, y):
        D, _, b = choice
        return super().envelope((D, self.ray(choice, d), b), d, y)

    def possible_row(self, d):
        k = self.D-d if self.band else self.D//2-(d+1)//2
        return span(self.j, self.j+k)

    def potential(self):
        best = s = 0
        for d, cnt in enumerate(self.by_layer):
            s += cnt
            best = max(best, s-d//4)
        return best

    def reserve(self):
        slots = self.possibilities(1, self.M)
        slots[0] &= ~self.hits[0]
        assert self.W-slots[0].bit_count() <= self.cost <= self.cont
        E = self.left.ends() & slots[0]
        assert E
        self.left.block[self.W] |= span(self.a+1, self.F) & ~E
        self.path = self.left.path()
        self.track = self.route(1, slots, self.path[-1])
        used = {}
        for x, y, _ in self.log:
            if x < self.W:
                continue
            d = x-self.Z
            assert d < 0 or d > self.M or y != self.track[d]
            hits = []
            for choice in self.rays:
                D, j, band = choice
                if d < D:
                    hit = y == self.ray(choice, d)
                elif d < D+6:
                    hit = (self.envelope(choice, d, y)-self.b(d, y)) % 3
                else:
                    hit = False
                if hit:
                    hits.append(choice)
            assert len(hits) <= 1
            if hits:
                used[hits[0]] = (d, y)
        self.killed = len(used)
        assert self.killed <= self.cont+self.other < self.g
        self.selected = next(r for r in self.rays if r not in used)
        self.rank = self.rays.index(self.selected)
        self.D, self.j, self.band = self.selected
        saved = 0
        for r in self.rays[:self.rank]:
            d, y = used[r]
            if 0 <= d <= self.M and self.hits[d] >> y & 1:
                assert d >= r[0]
            else:
                assert d >= self.D or not self.possible_row(max(0, d)) >> y & 1
                saved += 1
        assert self.cont-self.cost+saved >= min(self.rank, self.T)
        assert self.capacity(self.selected)+1+min(self.rank, self.T) >= self.g
        assert self.terminals().bit_count() >= self.g-self.other-self.cont+self.cost

    def read(self, x, y):
        assert len(self.log) < self.W+self.g-1
        assert 0 <= x <= self.H and 0 <= y <= self.H
        d = x-self.Z
        pl = 1 <= x <= self.W and self.F+1-x <= y <= self.F
        pr = 0 <= d <= self.M and span(*self.bands(d)[1]) >> y & 1
        if self.selected is None and pr:
            self.by_layer[d] += 1
            new = self.potential()
            assert self.cost <= new <= self.cost+1
        if self.selected is None and self.other+self.cont < self.g:
            if self.positive+(new if pr else self.cost)+pl == self.W:
                assert pl or pr
                if pr:
                    self.by_layer[d] -= 1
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
                self.cost = new
            else:
                self.other += 1
                if self.W <= x <= self.Z+self.M:
                    self.ban[max(0, d)] |= 1 << y
        self.log.append((x, y, val % 3))
        return val % 3


def base(a):
    s = Ranked(a)
    grid = list(blank(a)) + [pack(profile(a))]
    for d in range(s.M):
        grid.append(pack(s.word(d)))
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


def order(a, mode):
    s = Ranked(a)
    g, W, F, A = s.g, s.W, s.F, s.Z
    rng = Random(100*a+mode)
    if mode in (1, 2, 3, 4, 5, 6, 15):
        # Try to cross out each of the first g-1 candidates. Pin the
        # intended middle path near W by inspecting the other seam heights.
        for y in range(a+1, F+1):
            if y != W and s.positive+s.cost < W-1 and mode not in (6, 15):
                s.read(W, y)
        for D, j, up in s.rays[:g-1]:
            if mode == 1:
                s.read(W, j+D if up else j)
            elif mode == 2 or mode == 3 and up:
                d = rng.randrange(D)
                s.read(A+d, j+D-d if up else j)
            elif mode == 4:
                s.read(A+D+2, W+1 if up else a+1-D//4)
            else:
                s.read(A+D+2, F-D//2-4 if up else a+2-D//4)
    elif mode == 7:
        for d in range(g):
            s.read(A+d, W)
    elif mode == 8:
        for d in range(g-1):
            s.read(A+4, a+1+d)
    elif mode == 9:
        for t in range(g-1):
            s.read(A+rng.randrange(s.M), rng.randrange(1, s.H))
    elif mode == 10:
        for y in range(1, W+g):
            s.read(W-1, y)
    elif mode in (11, 12):
        for k in range(W-1):
            s.read(k+1, F-k+int(mode == 11 and k > 0))
    elif mode == 13:
        for D, j, up in s.rays:
            if up:
                s.read(A, j+D)
    elif mode == 14:
        for k in range(g-1):
            s.read(A, F-k)
    seed = 73
    while len(s.log) < W+g-1:
        if not s.selected:
            if s.positive+s.cost < W-1:
                x, y = W, F-s.positive
            elif mode == 14:
                x, y = A, a+2
            else:
                x, y = 1, F
        else:
            p = len(s.log)-s.W-s.other-s.cont+s.cost
            if mode in (0, 11, 12, 13, 15):
                d = s.D-1-p//2
                x, y = A+d, s.j+p%2
            elif mode == 9:
                x, y = A+seed % s.D, s.j+seed % g
            else:
                m = s.terminals()
                x, y = W, first(m) if mode % 2 else m.bit_length()-1
        val = s.read(x, y)
        seed = (31*seed+7*x+y+val) % 16001
    return s


def exercise():
    turns = lower = off = forced = kill = credit = 0
    for a in (288, 576):
        bg = base(a)
        for mode in range(16):
            s = order(a, mode)
            s.check(bg)
            turns += s.selected is not None
            lower += bool(s.selected and s.band == 0)
            off += sum(x != s.W for x, y, z in s.log)
            forced += s.forced
            kill += s.killed
            credit += s.cont-s.cost
            print(a, mode, s.selected, s.killed, getattr(s, "rank", None),
                  s.cont-s.cost, s.forced)
    print("turns, lower, off seam, forced, killed, credit",
          turns, lower, off, forced, kill, credit)


if __name__ == "__main__":
    exercise()
