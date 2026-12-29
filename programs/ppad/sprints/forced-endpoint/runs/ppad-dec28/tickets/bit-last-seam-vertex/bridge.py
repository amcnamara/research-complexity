"""Replay the switch from the left cone to an unwatched right strip."""
from itertools import product

from cone import Fan, inspect, label


def base(W, d, y):
    r = min(W-d, y, 2*W-y)
    return min(r, max(-r, min(y-W+d//2, 2*W-y-d//2)))


def strip(W, D, i, z, y):
    return min(base(W, D+z, y), max(y-W+D//2+z-3, 2*i-W+D//2-2-y))


def span(lo, hi):
    return (1 << (hi+1)) - (1 << lo)


def first(bits):
    assert bits
    return (bits & -bits).bit_length()-1


class Game:
    def __init__(self, W):
        self.start = Fan(W)
        self.W, self.K, self.g = W, W-2, W//16
        self.F = 3*W//2
        self.M = 8*self.g-6
        self.a = self.b = self.c = self.forced = 0
        self.answers = []
        self.D = None
        self.initial = None
        self.forward = None
        self.block = [0]*(self.M+1)

    def peak(self, d):
        return self.F-d//2

    def ray(self, D, d):
        return self.F+1+D//2-d

    def possible(self, d):
        return span(self.W//2+1, self.peak(d)-2)

    def turns(self):
        return range(2*self.g, self.M+1, 6)

    def extend(self):
        reach = self.possible(self.M) & ~self.block[self.M]
        valid = [0]*(self.M+1)
        valid[self.M] = reach
        for d in reversed(range(self.M)):
            reach = (reach | (reach << 1)) & self.possible(d)
            if d:
                reach &= ~self.block[d]
            assert (self.possible(d) & ~reach).bit_count() <= self.b
            valid[d] = reach
        s = self.start.ends() & reach
        assert s
        W = self.W
        self.start.blocked[W] |= self.possible(0) & ~s
        self.forward = self.start.path()
        for d in range(1, self.M+1):
            j = self.forward[-1]
            self.forward.append(j - (1 - (valid[d] >> j & 1)))
            assert valid[d] >> self.forward[-1] & 1

        used = set()
        for x, y, _ in self.answers:
            d = x-W
            hits = [D for D in self.turns() if
                    (D <= d < D+6 and
                     (strip(W, D, self.forward[W+D], d-D, y)-base(W, d, y)) % 3)
                    or (0 <= d < D and y == self.ray(D, d))]
            assert len(hits) <= 1
            used.update(hits)
        assert len(used) <= self.b+self.c < self.g
        self.D = min(set(self.turns()) - used)
        self.initial = self.c
        assert self.terminals()

    def available(self, d):
        return span(self.peak(d)+1, self.ray(self.D, d))

    def terminals(self, record=None):
        S = 1 << self.ray(self.D, self.D)
        for d in reversed(range(self.D)):
            S = (S | (S << 1)) & self.available(d) & ~self.block[d]
            if record is not None:
                record[d] = S
        return S

    def path(self):
        S = [0]*self.D
        row = first(self.terminals(S))
        path = [row]
        for d in range(1, self.D):
            row -= 1 - (S[d] >> row & 1)
            assert S[d] >> row & 1
            path.append(row)
        path.append(self.ray(self.D, self.D))
        assert path[-2]-path[-1] in (0, 1)
        return path

    def after(self, x, y):
        W, D = self.W, self.D
        d = x-W
        if d < 0:
            return label(W, x, y, self.forward[x] == y)
        if D <= d < D+6:
            return (2+strip(W, D, self.forward[W+D], d-D, y)) % 3
        v = 2+base(W, d, y)
        if d < D:
            if y == self.forward[x]:
                v -= 2-d%2
            elif self.available(d) >> y & 1:
                self.block[d] |= 1 << y
                if not self.terminals():
                    assert d > 0
                    self.block[d] ^= 1 << y
                    v += 2-d%2
                    self.forced += 1
        return v % 3

    def read(self, x, y):
        W = self.W
        d = x-W
        assert len(self.answers) < self.K+self.g-1
        if self.D is None:
            if 1 <= x <= W and ((x <= 3 and y == self.F+1-x) or
                                 (x > 3 and self.F-x+1 <= y <= self.F-2)):
                self.a += 1
                ans = self.start.read(x, y)
            else:
                if 1 <= d <= self.M and self.possible(d) >> y & 1:
                    self.b += 1
                else:
                    self.c += 1
                if 0 <= d <= self.M:
                    self.block[d] |= 1 << y
                ans = label(W, x, y) if d < 0 else (2+base(W, d, y)) % 3
            assert self.a < self.K
            self.answers.append((x, y, ans))
            if self.a+self.b == self.K-1 and self.b+self.c < self.g:
                self.extend()
        else:
            ans = self.after(x, y)
            self.answers.append((x, y, ans))
            assert self.terminals().bit_count() >= (
                1+self.D//2-self.initial-(len(self.answers)-self.a-self.b-self.c))
        return ans

    def verify(self, grid):
        W, D = self.W, self.D
        if D is None:
            f = self.start.path()
        else:
            f, ret = self.forward, self.path()
        for side in [0, 1]:
            test = [col.copy() for col in grid]

            def update(x, y, c):
                test[x][label(W, x, y) if x < W else
                        (2+base(W, x-W, y)) % 3] ^= 1 << y
                test[x][c % 3] |= 1 << y

            for x in range(1, W):
                update(x, f[x], label(W, x, f[x], True))
            if D is None:
                x = W-1+side
                if side:
                    update(W, f[W], label(W, W, f[W], True))
                face = (x, f[x]-1, 1, 1)
            else:
                for d in range(D):
                    i, j = f[W+d], ret[d]
                    update(W+d, i, 2+base(W, d, i)-(2-d%2))
                    if d >= side:
                        update(W+d, j, 2+base(W, d, j)+(2-d%2))
                for z in range(6):
                    for y in range(2*W+1):
                        update(W+D+z, y, 2+strip(W, D, f[W+D], z, y))
                face = (W-1+side, ret[side]-1+side, 1-side, 1)
            for x, y, c in self.answers:
                assert test[x][c] >> y & 1, (x, y, c)
            assert inspect(test) == {face}, (face, inspect(test))


def background(W):
    table = []
    for x in range(2*W+1):
        col = [0]*3
        for y in range(2*W+1):
            c = label(W, x, y) if x < W else (2+base(W, x-W, y)) % 3
            col[c] |= 1 << y
        table.append(col)
    return table


def order(W, mode):
    game = Game(W)
    F, g, K = game.F, game.g, game.K
    seed = 2
    for k in range(K+g-1):
        if game.D is not None:
            D = game.D
            t = len(game.answers)-game.a-game.b-game.c
            lo, hi = first(game.terminals()), game.terminals().bit_length()-1
            x, y = [(W, lo), (W, hi), (W+1, lo),
                    (W+D-2-t, game.ray(D, D-2-t)),
                    (W+seed % D, hi), (W, lo), (W, hi)][mode % 7]
        elif k < g-1 and mode in (1, 2, 3, 4, 5):
            D = 2*g+6*k
            x, y = [(W+D, F-D//2+1),  # probe each possible apex but one
                    (W, F+1+k),        # block upper seam sites
                    (W+1, W//2+1+k),   # bar low entrances from the right
                    (W+1, F+D//2),     # cut the canonical rays
                    (W+D+2, W+1)][mode-1]
        elif mode == 6:
            x, y = W+1, 1+k
        elif mode == 7:
            x, y = (W+1, W//2+1+k) if k < g else (W, F-2-(k-g))
        elif mode == 8:
            x, y = (W-1, F-2-k) if k < K-1 else (W+1, F+1)
        elif mode == 9:
            x, y = k+4, F-2-k
        elif mode == 10:
            x, y = k+4, F-3-k
        elif mode == 11:
            x, y = (W, W//2+1+k) if k % 2 else (W, F-2-k)
        else:
            x, y = W, F-2-k+(g-1 if mode in range(1, 6) else 0)
        assert 0 <= x <= 2*W and 0 <= y <= 2*W
        c = game.read(x, y)
        seed = (53*seed + 11*x + 5*y + c) % (2*W+1)
    return game


if __name__ == "__main__":
    turns = total = off = probes = forced = visits = 0
    for W in (576, 1152):
        grid = background(W)
        for mode in range(12):
            game = order(W, mode)
            game.verify(grid)
            turns += game.D is not None
            total += 2
            visits += 16*W*W
            off += sum(x != W for x, y, _ in game.answers)
            probes += len(game.answers)
            forced += game.forced
    print("turns, grids, triangle positions, probes, off seam, forced return",
          turns, total, visits, probes, off, forced)
