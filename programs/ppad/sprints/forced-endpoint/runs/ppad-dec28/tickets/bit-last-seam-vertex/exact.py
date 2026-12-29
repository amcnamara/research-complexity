"""The public turn sites and the two sets of possible seam pivots."""
from collar import b, shift
from pace import Pace, base, profile, span, first


class Restricted(Pace):
    def __init__(self, a):
        super().__init__(a)
        self.rays = [r for r in self.rays if self.capacity(r) >= 22]
        self.g = len(self.rays)
        assert self.g == 3*self.T-14
        self.middle = set(range(a+4, self.F-3))
        self.returns = set(range(1, 3*self.T+2)) | set(
            range(self.F+6, self.F+5*self.T+10))
        assert len(self.middle) == self.K
        assert len(self.returns) == 8*self.T+5 <= self.K

    def endpoints(self):
        # Exact terminal sets and nonzero signals at every one of the
        # public sites. A path staying high until a fall is compulsory is
        # sufficient for testing the local join boundary.
        x = self.F-4
        self.track = [x-d//2 for d in range(self.M+1)]
        terms = 0
        for k, candidate in enumerate(self.rays):
            self.D, self.j, self.band = candidate
            d, j = self.D, self.j
            assert self.capacity(candidate)+1+k >= self.g+22
            mask = self.terminals()
            assert mask == self.possible_row(0)
            assert mask.bit_count() == self.capacity(candidate)+1
            terms |= mask
            s = self.amp(d, self.band, j)
            assert (self.envelope(candidate, d, j)-self.b(d, j)) % 3 == s
        assert {y for y in range(self.H+1) if terms >> y & 1} == self.returns
        self.distinguish()
        self.track = None

    def distinguish(self):
        for t in (9, 12):
            d, y = 6*t, self.F+6-t
            assert (d, y, 2) in self.rays
            assert (b(self.a, y)-self.b(d, y)) % 3 == 2
            for r in self.rays:
                if r[0] <= d < r[0]+8:
                    diff = (self.envelope(r, d, y)-self.b(d, y)) % 3
                    assert diff in (0, 1)
                elif d < r[0]:
                    assert self.track[d] < y and self.amp(d, r[2], y) == (
                        1 if r[2] else 2)

    def certify(self, bg):
        if self.selected is None:
            self.left.block[self.W] |= span(self.a+1, self.F) & ~self.interval(0)
            self.path = self.left.path()
        self.check(bg)
        i = self.path[-1]
        assert i in self.middle
        if self.selected is not None:
            d, j, band = self.selected
            assert (self.envelope(self.selected, d, j)-self.b(d, j)) % 3
            first_site = self.ret_path()[0]
            assert first_site in self.returns
            measured = self.returns
        else:
            for d, j, _ in self.rays:
                assert bg[self.Z+d][(2+self.b(d, j)) % 3] >> j & 1
            first_site = None
            measured = self.middle
        for side in (0, 1):
            seam = (profile(self.a, i) if side else
                    profile(self.a, i, first_site) if self.selected else profile(self.a))
            changed = {y for y, (h, z) in enumerate(zip(seam, profile(self.a)))
                       if y in measured and (h-z) % 3}
            if self.selected:
                assert changed == (set() if side else {first_site})
            else:
                assert changed == ({i} if side else set())


def play(a, mode):
    s = Restricted(a)
    s.endpoints()
    if mode < 6:
        for D, j, band in s.rays[:s.g-1]:
            if mode in (0, 1):
                s.read(s.Z+D, j)
            elif mode in (2, 3):
                s.read(s.Z+D+(5 if band else 4),
                       s.F-D//2-12 if band else a+9-D//6)
            else:
                s.read(s.W, j+D if band else j)
    elif mode in (6, 7):
        for D, j, band in s.rays:
            s.read(s.Z+D, j)
    elif mode == 8:
        for j in s.returns:
            if s.other < s.g-1:
                s.read(s.W, j)
    elif mode == 9:
        for y in range(1, s.K+s.g):
            s.read(s.W-1, y)
    while len(s.log) < s.K+s.g-1:
        if s.selected is None:
            if s.positive+s.loss < s.K-1:
                x, y = s.W, a+4+s.positive if mode % 2 else s.F-4-s.positive
            else:
                x, y = 1, s.F
        else:
            m = s.terminals()
            x, y = s.W, first(m) if mode % 2 else m.bit_length()-1
        s.read(x, y)
    return s


def compare(a):
    F, W = 3*a, 2*a
    queries = [(6*t, F+6-t) for t in (9, 12)]
    queries.extend([(a, a), (a+1, F+1)])
    initial = [b(a, y) for d, y in queries]

    def readings(col):
        return [min(W-d-1, max(d+1-W, val)) % 3
                for val, (d, y) in zip(col, queries)]

    ordinary = readings(initial)
    trials = 1
    returns = list(range(1, a+1))+list(range(F+1, 4*a))
    offsets = [[0 if y < j else (2 if j <= a else 1) if y == j else 3
                for _, y in queries] for j in returns]
    for i in range(a+1, F+1):
        u = [h-(0 if y < i else shift(a, W, y) if y == i else 3)
             for h, (_, y) in zip(initial, queries)]
        for j, add in zip(returns, offsets):
            got = readings([x+t for x, t in zip(u, add)])
            assert got[0] == ordinary[0] or got[1] == ordinary[1]
            assert (got[2] != ordinary[2]) == (j <= a)
            assert (got[3] != ordinary[3]) == (j > F)
            trials += 1
    return trials


if __name__ == "__main__":
    turns = off = scans = cases = 0
    for a in (288, 576):
        print("collar words", compare(a))
        bg = base(a)
        for mode in range(12):
            game = play(a, mode)
            game.certify(bg)
            cases += 1
            turns += game.selected is not None
            off += sum(x != game.W for x, _, _ in game.log)
            scans += 64*a*a
        print(a, "adaptive, one batch", game.K+game.g, game.K+len(game.returns))
    print("cases, turns, off seam, triangle positions", cases, turns, off, scans)
