"""Return with a given crossing and band. Verify both seam stops."""
from random import Random
from anchor import front
from collar import blank, profile, inspect
from gap import pack
from tilt import first


class Fan:
    def __init__(self, a, i, upper):
        self.a, self.i, self.up = a, i, upper
        self.W, self.A, self.F, self.H = 2*a, 2*a+1, 3*a, 4*a
        self.low = self.F+1 if upper else 1
        self.n = a-upper
        self.D = (self.n-1)*(1 if upper else 2)
        self.p = list(profile(a, i))
        self.block = [0]*(self.D+1)
        self.forced = 0
        self.log = []
        self.count = 0

    def fall(self, d):
        return self.up or d % 2 == 0

    def amp(self, d):
        return 1+d % 2 if self.up else 2-d % 2

    def lift(self, d, y, j):
        a, F, H = self.a, self.F, self.H
        m = H-self.A-d
        d = min(d, self.D)
        jump = 0 if y < j else self.amp(d) if y == j else 3
        if self.up:
            k = (d+1)//2
            if y <= F:
                z = min(self.p[y], a-3-k+F-y)
            else:
                z = max(y-H, H-y-3-k+jump)
        else:
            z = -y+jump if y <= a else self.p[y]+3
        return min(m, max(-m, z))

    def ends(self):
        b = (1 << self.low) & ~self.block[self.D]
        for d in reversed(range(self.D)):
            if self.fall(d):
                b |= b << 1
            b &= ~self.block[d]
        return b

    def route(self):
        out = [first(self.ends())]
        # Use the selected endpoint to recover a path from the apex.
        keep = [0]*(self.D+1)
        keep[0] = 1 << out[0]
        for d in range(self.D):
            b = keep[d]
            if self.fall(d):
                b |= b >> 1
            keep[d+1] = b & ~self.block[d+1]
        out = [self.low]
        for d in reversed(range(self.D)):
            y = out[-1]
            if not (keep[d] >> y) & 1:
                assert self.fall(d)
                y += 1
            assert (keep[d] >> y) & 1
            out.append(y)
        return out[::-1]

    def read(self, x, y):
        assert self.W <= x <= self.H and 0 <= y <= self.H
        assert len(self.log) < self.n-1
        d = max(0, x-self.A)
        if d <= self.D and self.low <= y <= self.low+self.n-1:
            self.count += 1
            old = self.block[d]
            self.block[d] |= 1 << y
            if not self.ends():
                assert d
                self.block[d] = old
                self.forced += 1
        assert self.ends().bit_count() >= self.n-self.count
        j = self.route()[min(d, self.D)]
        z = self.p[y] if x == self.W else self.lift(d, y, j)
        self.log.append((x, y, (z+2) % 3))
        return (z+2) % 3

    def check(self, bg, path=None):
        path = self.route() if path is None else path
        j = path[0]
        grid = []
        for d in range(self.H-self.A+1):
            h = path[min(d, self.D)]
            col = [self.lift(d, y, h) for y in range(self.H+1)]
            assert col[0] == col[-1] == 0
            assert all(abs(v-z) <= 1 for v, z in zip(col, col[1:]))
            if d:
                assert all(abs(v-z) <= 1 for v, z in zip(prev, col))
                assert all(abs(v-z) <= 1 for v, z in zip(prev[1:], col))
            else:
                assert col == list(profile(self.a, self.i, j))
            grid.append(pack(col))
            prev = col
        pre = front(self.a, self.i, bg)
        for side in (0, 1):
            whole = pre + [pack(self.p) if side else grid[0]] + grid
            assert inspect(whole) == {
                (self.W-1+side, j-int(not self.up), int(not self.up), 1)}
            assert all((whole[x][c] >> y) & 1 for x, y, c in self.log)


def small():
    count = 0
    for a in (6, 8):
        bg = list(blank(a))
        for i in range(a+1, 3*a+1):
            for up in (False, True):
                t = Fan(a, i, up)
                for moves in range(1 << (t.n-1)):
                    path = [t.low]
                    mask = moves
                    for d in reversed(range(t.D)):
                        path.append(path[-1]+(mask & 1 if t.fall(d) else 0))
                        if t.fall(d):
                            mask >>= 1
                    t.check(bg, path[::-1])
                    count += 1
    return count


def large():
    rng = Random(7921)
    cases = away = forced = scans = 0
    a = 288
    bg = list(blank(a))
    for up in (False, True):
        for mode in range(6):
            t = Fan(a, [a+1, 3*a, a+2, 2*a, 3*a-1, 3*a][mode], up)
            x, y = t.H, t.low
            last = 0
            for s in range(t.n-1):
                if mode == 0:
                    x, y = t.W, t.low+s
                elif mode == 1:
                    x, y = t.A, t.low+t.n-1-s
                elif mode in (2, 3):
                    d = t.D-s
                    x = t.A+d
                    y = t.low+(s if up else s//2)*int(mode == 2)
                elif mode == 4:
                    x, y = t.A+s, t.low+(s+last) % t.n
                else:
                    x, y = rng.randint(t.A, t.H), rng.randint(0, t.H)
                last = t.read(x, y)
                away += x != t.W
            t.check(bg)
            cases += 1
            forced += t.forced
            scans += 4*t.H*t.H
    return cases, away, forced, scans


if __name__ == "__main__":
    print("small full paths", small())
    print("transcripts, off seam, forced, triangle positions", large())
