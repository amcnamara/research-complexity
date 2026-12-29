"""Stress the sparse construction on the actual square with bit-parallel rows."""
from itertools import product
from math import comb
from pairs import colour, inspect


def pack(start, stop, field):
    return sum(1 << y for y in range(start, stop) if field(y))


def lane(a, y):
    return min(0, max(-3, a-y))


class Prefix:
    def __init__(self, n, t):
        self.n = n
        self.t = t
        self.H, self.W = 1152*n, 576*n
        self.bound = self.H//6-n-2
        self.mobile = t % 2 == 0
        self.all = (1 << (self.H+1))-1
        self.blank = [0, 0, self.all]
        self.cols = [self.blank]*(self.H+1)
        self.cols[0] = [self.all ^ 15, 15, 0]
        low = sum(1 << (7+3*i) for i in range(t//2))
        self.cols[self.H-3] = [low, 2*low, self.all ^ (3*low)]
        self.supplied = {(self.H-4, 7+3*i, 1, 1) for i in range(t//2)}
        self.supplied |= {(self.H-3, 7+3*i, 0, -1) for i in range(t//2)}
        self.x, self.a = 1, 2
        if self.mobile:
            self.cols[1] = self.pulse(self.a)
        else:
            self.supplied.add((0, 3, 0, 1))
        self.reads = []
        self.col, self.row = set(), set()
        self.triggers = self.skips = self.rises = 0

    def pulse(self, a):
        return [1 << (a+2), 1 << (a+1), self.all ^ (3 << (a+1))]

    def read(self, x, y):
        if self.mobile and self.x < x <= self.W and y-self.a in (1, 2):
            self.triggers += 1
            a, b, j = self.a, self.a+2, self.x
            while j+1 in self.col or j+2 in self.col:
                self.skips += 1
                j += 2
            while b+1 in self.row or b+2 in self.row:
                self.rises += 1
                b += 2
            for c in range(self.x+1, j+1):
                self.cols[c] = self.pulse(a)
            for z in (1, 2):
                def height(h):
                    return max(lane(a, h), min(lane(b, h), z-3))
                zero = pack(a+1, b+3, lambda h: height(h) == -2)
                one = pack(a+1, b+3, lambda h: height(h) == -1)
                self.cols[j+z] = [zero, one, self.all ^ (zero | one)]
            self.x, self.a = j+3, b
            self.cols[self.x] = self.pulse(b)
        else:
            self.col.add(x)
            self.row.add(y)
        c = colour(self.cols, x, y)
        self.reads.append((x, y, c))
        r = len(self.reads)
        assert r <= self.bound and self.x <= 1 + 2*r+self.triggers <= self.W-5
        assert self.a <= 2+2*r <= self.H-4
        return c

    def bands(self):
        hits = {y//6 for _, y, _ in self.reads if y % 6}
        return [y for y in range(0, self.H, 6)
                if y//6 not in hits and
                (not self.mobile or y+6 < self.a+1 or y > self.a+2)]

    def finish(self):
        f = 2*self.n-1-self.t
        bands = self.bands()
        assert len(bands) >= self.n
        coeff = 0
        for votes in product((0, 1), repeat=f):
            cols, expected = self.cols.copy(), self.supplied.copy()
            if self.mobile:
                X = self.W-1+votes[-1]
                for x in range(self.x+1, X+1):
                    cols[x] = self.pulse(self.a)
                expected.add((X, self.a+1, 0, 1))
            for k in range(f//2):
                base = bands[k]
                pos, neg = votes[2*k:2*k+2]
                i, j = 1-pos, neg
                for yy, left, s in ((1, i, 1), (4, j, -1)):
                    expected.add((self.W-4 if left else self.W+3, base+yy, left, s))
                for z in range(7):
                    x = self.W-3+z
                    old = cols[x]
                    assert old[2] >> base & 127 == 127
                    cols[x] = old.copy()
                    for y in range(7):
                        A, B = min(3, y), max(0, y-3)
                        u, v = i*A-j*B, (i-1)*A+(1-j)*B
                        c = (2 + min(u, max(v, 3-z))) % 3
                        cols[x][2] &= ~(1 << (base+y))
                        cols[x][c] |= 1 << (base+y)
            assert all(colour(cols, x, y) == c for x, y, c in self.reads)
            seen = inspect(cols)
            assert seen == expected and self.supplied <= seen
            assert sum(s > 0 for *_, s in seen) == self.n
            D = sum(s for x, y, k, s in seen if x >= self.W)
            assert D == sum(votes) - f//2
            coeff += (-1)**(f-sum(votes))*(D > 0)
        if f:
            assert coeff == (-1)**(f-f//2-1) * comb(f-1, f//2)
        return 2**f, 2*self.H**2*2**f, self.triggers, self.skips, self.rises


def run(n, t, mode):
    p = Prefix(n, t)
    seed = sum(x+y+k+s for x, y, k, s in p.supplied) + 11
    for h in range(p.bound if mode != "empty" else 0):
        if mode == "chase":
            x, y = p.x+1, p.a+1
        elif mode == "far":
            x, y = p.W, p.a+2
        elif mode == "joint":
            x, y = (p.x+2, p.a+3) if h % 2 == 0 else (p.W, p.a+1)
        elif mode == "bands":
            x, y = p.W-3, 6*h+1
        else:
            x, y = ((seed % (p.H+1), (seed//5) % (p.H+1)),
                    (p.W-1, p.a+2), (p.H-3, 7), (2, 7), (p.W, p.a+1))[h % 5]
        seed = (73*seed+11*p.read(x, y)+x+3*y) % (p.H**2)
    return p.finish()


if __name__ == "__main__":
    runs = [run(n, t, mode) for n, t in ((1, 0), (2, 2), (2, 1), (3, 2), (3, 1), (3, 5))
            for mode in ("chase", "far", "joint", "bands", "adaptive", "empty")]
    print("trees, grids, triangles, triggers, skipped guards, skipped heights",
          len(runs), *map(sum, zip(*runs)))
