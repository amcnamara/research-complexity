"""Rectangular routers and alignment of multiscale binary trees."""
from collections import Counter, defaultdict
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"bit-logarithmic-raw"))
from routes import S, E, N, W, PIN, ORDER, STEP, Layout, tiles


class Rectangle(Layout):
    def __init__(self, m, width, xs):
        super().__init__(m)
        self.width = width
        self.xs = xs
        self.index = {x: j for j, x in enumerate(xs)}
        assert len(self.index) == m and sorted(xs) == xs
        assert 2 <= xs[0] and xs[-1] < self.col(0)

    def col(self, v):
        return self.width-self.n-1+v

    def stem(self, v):
        a, j = divmod(v, self.m)
        d = ORDER[a]
        x, y = self.col(v), self.turn(v)
        path = [(x, self.h), (x, y)]
        if d in (W, E):
            return path+[(-1 if d == W else self.width, y)]
        w = self.width-1 if d == PIN else self.xs[j]
        return path+[(w, y), (w, self.u if d == N else -1)]

    def touches(self, x, y):
        # Column zero has no verticals in the parent. Keep just its row list.
        ids = super().touches(0, y)
        if x in self.index:
            ids.update(self.slot(a, self.index[x]) for a in (S, N))
        elif self.col(0) <= x < self.col(self.n):
            ids.add(x-self.col(0))
        elif x == self.width-1:
            ids.add(self.slot(PIN))
        assert len(ids) <= 4
        return ids

    def compare(self, data, counts):
        table = defaultdict(lambda: [0]*4)

        def draw(path):
            for (x, y), (a, b) in zip(path, path[1:]):
                dx = (a > x)-(a < x)
                dy = (b > y)-(b < y)
                d = STEP.index((dx, dy))
                while (x, y) != (a, b):
                    assert not table[x, y][d] and not table[x+dx, y+dy][d ^ 2]
                    table[x, y][d] = -1
                    x, y = x+dx, y+dy
                    table[x, y][d ^ 2] = 1

        ends = Counter()
        for v, (sign, mate) in data.items():
            path = self.stem(v)
            draw(path[::-1] if sign == 1 else path)
            if mate is None:
                ends[self.col(v), self.h, sign] += 1
            else:
                assert data[mate] == (-sign, v)
                if sign == 1:
                    l, r = self.col(v), self.col(mate)
                    draw([(l, self.h), (l, v+1), (r, v+1), (r, self.h)])

        for x in range(self.width):
            for y in range(self.u):
                s = self.local(x, y, lambda v: data.get(v, (0, None)))
                assert s == tuple(table[x, y])
                typ = tiles.kind(s)
                counts[typ] += 1
                if typ == "ends":
                    assert s.count(0) == 3
                    ends[x, y, sum(s)] -= 1
                if (x, y) == (self.width-1, 0):
                    assert s == ((1, 0, -1, 0) if self.slot(PIN) in data else tiles.zero)
        assert not any(ends.values())


def paths():
    rng = Random(4973)
    counts = Counter()
    for m in (2, 4, 8, 16):
        for i in range(12):
            gap = rng.randrange(1, 11)
            xs = [2+j+(gap if j >= m//2 else 0) for j in range(m)]
            router = Rectangle(m, 10*m+gap+16, xs)
            slots = list(range(4*m))
            rng.shuffle(slots)
            ins, outs = slots[i % 3::2], slots[(i % 3)+1::2]
            if i % 2:
                ins.append(router.slot(PIN))
            rng.shuffle(ins)
            data = {v: (1, None) for v in ins}
            data.update({v: (-1, None) for v in outs})
            for v, w in zip(ins, outs[i % 5:]):
                data[v], data[w] = (1, w), (-1, v)
            router.compare(data, counts)
    print("48 layouts", dict(counts))


def dimensions(p):
    a = (p.bit_length()-1)//2
    k, h, ell = 1 << a, 3*a, a+10
    base = (1 << 20)*p
    assert k*k <= p < 4*k*k
    prev = w = u = offset = 0
    for level in range(-2*ell, 2*h+1):
        j = (abs(level)+1)//2
        b = base << j if level >= 0 else (base+(1 << j)-1) >> j
        assert b >= 1024*k
        m = 4*b
        assert prev <= m and offset+prev <= u
        width = u+2*m+4*m+9
        assert 2+offset+m-1 < width-(4*m+1)-1
        assert 2+u <= width
        prev, w, u, offset = m, width, 2*w+8*m+16, w+4*m+3+2+2*m
        assert offset+m <= u
    d, m = prev, 2*prev
    assert d == 4*base*k**3
    side = 8*m+16+w+u+2*m+4*m+1+16
    assert 2+d-1 < 4+d+offset
    assert 4+d+offset+d-1 < 4+d+u < side-(4*m+1)-1
    assert 8*m+16+w <= side
    assert side <= 4096*base*k**3*(1+h+ell)
    assert 12*p*8*2/base+12*p/4**ell < 1/2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    tiles.check()
    paths()
    inputs = [2**i+j for i in range(2, 101) for j in (-1, 0, 1)]
    for p in inputs:
        dimensions(p)
    print(len(inputs), "side and alignment tests")
