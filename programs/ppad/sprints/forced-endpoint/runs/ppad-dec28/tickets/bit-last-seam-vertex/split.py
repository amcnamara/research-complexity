"""A trigger that may cut many middle starting heights in one probe."""
from random import Random
from ranked import Ranked, base, span, first


def phase(s, i):
    if s >> i & 1:
        return "live"
    low = bool(s & ((1 << i)-1))
    high = bool(s >> (i+1))
    assert low or high
    return "gap" if low and high else "below" if low else "above"


class Split(Ranked):
    def __init__(self, a):
        super().__init__(a)
        self.g = 2*self.T-10
        self.jump = self.charged = self.loss = self.short = 0
        self.history = []

    def stages(self, chosen, slots, mask):
        paid = [0]*(self.M+1)
        for d, y in chosen:
            paid[d] |= 1 << y
        prev = None
        slots[0] &= ~mask[0]
        intervals = []
        for t in reversed(range(1, self.M+1)):
            status = phase(slots[t], self.track[t])
            if status != prev:
                intervals.append([status, t-1, t])
                prev = status
            intervals[-1][1] = t-1
        names = [p for p, _, _ in intervals]
        assert names.count("live") <= 2 and names.count("gap") <= 1
        assert names.count("above")+names.count("below") <= 1
        for status, lo, hi in intervals:
            def miss(d):
                l, h = self.bands(d)[1]
                return h-l+1-slots[d].bit_count()
            ordinary = sum((mask[d] & ~paid[d]).bit_count() for d in range(lo, hi))
            extra = {"live": 4, "gap": 4, "above": 2, "below": 2}
            assert miss(lo)-miss(hi) <= ordinary+extra[status]
        self.history = names

    def commit(self, d0, y0, right):
        slots = self.possibilities(1, self.M)
        slots[0] &= ~self.hits[0]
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
                D = choice[0]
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
        self.selected = next(r for r in self.rays if r not in used)
        self.rank = self.rays.index(self.selected)
        self.D, self.j, self.band = self.selected
        charged = []
        for r in self.rays[:self.rank]:
            d, y = used[r]
            if 0 <= d <= self.M and self.hits[d] >> y & 1:
                assert r[0] < d < r[0]+6
                assert (y > self.track[d]) == bool(r[2])
                charged.append((d, y))
            else:
                assert d >= self.D or not self.possible_row(max(0, d)) >> y & 1
        self.charged = len(charged)
        mask = self.hits[:]
        if right:
            self.hits[d0] |= 1 << y0
        new = self.possibilities(1, self.M)
        self.stages(charged, new, self.hits)
        self.hits = mask
        deficit = self.W-new[0].bit_count()
        self.short = deficit+self.charged-self.cont-int(right)
        assert self.short <= 14
        self.jump = deficit-self.loss
        assert self.positive+int(not right)+deficit >= self.W
        assert self.capacity(self.selected)+1+self.rank >= self.g+14
        assert self.terminals().bit_count() >= self.W+self.g-1-len(self.log)

    def read(self, x, y):
        assert len(self.log) < self.W+self.g-1
        assert 0 <= x <= self.H and 0 <= y <= self.H
        d = x-self.Z
        pl = 1 <= x <= self.W and self.F+1-x <= y <= self.F
        pr = 0 <= d <= self.M and span(*self.bands(d)[1]) >> y & 1
        if self.selected is None and self.other+self.cont < self.g and (pr or pl):
            updated = self.loss
            if pr:
                old = self.hits[d]
                self.hits[d] |= 1 << y
                after = self.possibilities(1, self.M)[0] & ~self.hits[0]
                self.hits[d] = old
                updated = self.W-after.bit_count()
                assert self.loss <= updated <= self.cont+1
            if self.positive+pl+updated >= self.W:
                self.commit(d, y, pr)
            else:
                self.loss = updated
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


def play(a, mode):
    s = Split(a)
    F, W, A, g = s.F, s.W, s.Z, s.g
    rng = Random(1109*mode+a)
    if mode in (0, 1, 2, 3, 4, 5, 6):
        if mode in (0, 1, 2, 3):
            for y in range(a+1, F+1):
                if y != W:
                    s.read(W, y)
        for D, j, up in s.rays[:g-1]:
            if mode in (0, 4):
                s.read(W, j+D if up else j)
            elif mode == 1 or mode in (5, 6) and up:
                d = rng.randrange(D)
                s.read(A+d, j+D-d if up else j)
            else:
                s.read(A+D+2, F-D//2-4 if up else a+2-D//4)
    if mode in (7, 8, 9, 10, 11, 12):
        # Block a contiguous section at depth d except for its middle.
        # The last probe can close many previously available starting rows.
        d = (s.T//3)*4
        l, h = s.bands(d)[1]
        if mode in (7, 8):
            p = a+1
        elif mode in (9, 10):
            p = h-d//2
        else:
            p = W-d//2
        lo = max(l, p-d//2-(6 if mode >= 11 else 0))
        hi = min(h, p+d//2+1+(6 if mode >= 11 else 0))
        for y in range(lo, hi+1):
            if y != p:
                s.read(A+d, y)
        keep = {p if mode < 9 else p+d if mode < 11 else W}
        if mode % 2:
            keep.update([a+1, a+2, F-1, F])
        for y in range(a+1, F+1):
            if y not in keep and s.positive < W-s.loss-1:
                s.read(W, y)
        s.read(A+d, p)
        assert s.jump > 1
    if mode == 13:
        for _ in range(g):
            s.read(A+rng.randrange(s.M), rng.randint(1, s.H))
    if mode == 14:
        for k in range(g-1):
            s.read(A, F-k)
    seed = 93
    while len(s.log) < W+g-1:
        if not s.selected:
            if s.positive+s.loss < W-1:
                x, y = W, F-s.positive
            else:
                x, y = 1, F
        else:
            if mode in (3, 7, 8, 9, 11, 12):
                x = A+seed % s.D
                y = s.j+seed % (s.capacity(s.selected)+1)
            else:
                terminals = s.terminals()
                x, y = W, first(terminals) if mode % 2 else terminals.bit_length()-1
        v = s.read(x, y)
        seed = (31*seed+7*x+y+v) % 16001
    return s


def local():
    # One backward transition with arbitrary eligible heights.
    count = 0
    for h in range(2, 10):
        for at in range(h+1):
            for shift in (0, 1):
                for low, top in ((0, 1), (1, 1), (0, 0)):
                    i = at+shift
                    if not low <= i <= h+top:
                        continue
                    for T in range(1, 1 << (h+1)):
                        E = {y for y in range(h+1) if T >> y & 1}
                        P = (E | {y+1 for y in E}) & set(range(low, h+top+1))
                        old = set(range(h+1))-E
                        new = set(range(low, h+top+1))-P
                        case = phase(T, at)
                        if case == "live":
                            assert i in P
                            for S, c, k in ((lambda y, j: y < j, low, -1),
                                            (lambda y, j: y > j, 1-top, 1)):
                                m = sum(S(y, at) for y in old)
                                assert sum(S(y, i) for y in new) <= max(0, m-c), k
                        elif case == "gap":
                            assert len(new) <= len(old)-1
                        elif case == "above":
                            assert len(new) <= len(old)-low
                            assert all(y >= i for y in P)
                        else:
                            assert len(new) <= len(old)-(1-top)
                            assert all(y <= i for y in P)
                        count += 1
    return count


if __name__ == "__main__":
    print("local transitions", local())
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
                  s.charged, s.jump, s.short, s.history)
    print("turns, lower, off seam, killed, charged, largest jump",
          turns, lower, off, kill, charge, moves)
