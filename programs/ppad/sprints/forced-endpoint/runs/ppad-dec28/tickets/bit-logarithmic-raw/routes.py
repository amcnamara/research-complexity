"""Physical matching router. Compare fixed record reads against expanded paths."""
from collections import Counter, defaultdict
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"bit-correction-count"))
import tiles

S, E, N, W, PIN = range(5)
ORDER = (S, N, W, E, PIN)
STEP = tiles.step


class Layout:
    def __init__(self, m):
        self.m = m
        self.n = 4*m+1
        self.h = self.n+2
        self.u = 8*m+16

    def slot(self, side, j=0):
        return ORDER.index(side)*self.m+j

    def col(self, v):
        return self.m+2+v

    def turn(self, v):
        a, j = divmod(v, self.m)
        return self.h+1+[0, self.m, 2*self.m+1, 2*self.m+1, 2*self.m][a]+j

    def stem(self, v):
        """From the central endpoint outward, including one exterior step."""
        a, j = divmod(v, self.m)
        d = ORDER[a]
        x, y = self.col(v), self.turn(v)
        path = [(x, self.h), (x, y)]
        if d in (W, E):
            return path+[(-1 if d == W else self.u, y)]
        w = self.u-1 if d == PIN else 2+j
        return path+[(w, y), (w, self.u if d == N else -1)]

    def touches(self, x, y):
        """Independent of all record values."""
        ids = set()
        if 2 <= x < self.m+2:
            ids.update(self.slot(a, x-2) for a in (S, N))
        elif self.m+2 <= x < self.m+2+self.n:
            ids.add(x-self.m-2)
        elif x == self.u-1:
            ids.add(self.slot(PIN))
        k = y-(self.h+1)
        if 1 <= y <= self.n:
            ids.add(y-1)
        elif 0 <= k < 2*self.m:
            ids.add(k)
        elif k == 2*self.m:
            ids.add(self.slot(PIN))
        elif 2*self.m < k <= 3*self.m:
            ids.update(self.slot(a, k-2*self.m-1) for a in (W, E))
        assert len(ids) <= 4 and all(0 <= v < self.n for v in ids)
        return ids

    def local(self, x, y, read):
        s = [0]*4

        def segment(a, b, sign):
            dx = (b[0] > a[0])-(b[0] < a[0])
            dy = (b[1] > a[1])-(b[1] < a[1])
            d = STEP.index((dx, dy))
            if (min(a[0], b[0]) <= x <= max(a[0], b[0]) and
                    min(a[1], b[1]) <= y <= max(a[1], b[1])):
                if (x, y) != a:
                    assert not s[d ^ 2]
                    s[d ^ 2] = sign
                if (x, y) != b:
                    assert not s[d]
                    s[d] = -sign

        for v in self.touches(x, y):
            z, mate = read(v)
            if not z:
                continue
            path = self.stem(v)
            for a, b in zip(path, path[1:]):
                segment(a, b, -z)
            if mate is not None:
                row = 1+(v if z > 0 else mate)
                col = self.col(v)
                segment((col, self.h), (col, row), z)
                if z > 0:
                    segment((col, row), (self.col(mate), row), 1)
        return tuple(s)

    def check(self, data, count):
        table = defaultdict(lambda: [0]*4)

        def draw(path):
            for (x, y), (a, b) in zip(path, path[1:]):
                dx = (a > x)-(a < x)
                dy = (b > y)-(b < y)
                d = STEP.index((dx, dy))
                while (x, y) != (a, b):
                    assert table[x, y][d] == table[x+dx, y+dy][d ^ 2] == 0
                    table[x, y][d] = -1
                    x, y = x+dx, y+dy
                    table[x, y][d ^ 2] = 1

        want = Counter()
        for v, (z, mate) in data.items():
            route = self.stem(v)
            draw(route if z < 0 else route[::-1])
            if mate is None:
                want[self.col(v), self.h, z] += 1
            else:
                assert data[mate] == (-z, v)
                if z > 0:
                    a, b = self.col(v), self.col(mate)
                    draw([(a, self.h), (a, 1+v), (b, 1+v), (b, self.h)])
        found = Counter()
        for x in range(self.u):
            for y in range(self.u):
                s = self.local(x, y, lambda v: data.get(v, (0, None)))
                assert s == tuple(table[x, y])
                if tiles.kind(s) == "ends":
                    assert s.count(0) == 3
                    found[x, y, sum(s)] += 1
                if (x, y) == (self.u-1, 0):
                    assert s == ((1, 0, -1, 0) if self.slot(PIN) in data else tiles.zero)
                if (x, y) == (0, 0):
                    assert s == tiles.zero
                count[tiles.kind(s)] += 1
        assert found == want


def audit():
    tiles.check()
    rng = Random(1260)
    count = Counter()
    layouts = 0
    for m in (1, 4, 8, 16):
        a = Layout(m)
        for k in range(20):
            v = list(range(a.n-1))
            rng.shuffle(v)
            ins, outs = v[::2], v[1::2]
            if k >= 10:
                ins.append(a.slot(PIN))
            if k % 3:
                rng.shuffle(ins)
                ins = ins[k % 3:]
                outs = outs[k % 3:]
            data = {i: (1, None) for i in ins}
            data.update({i: (-1, None) for i in outs})
            for x, y in zip(ins, outs[:max(0, len(outs)-k % 4)]):
                data[x], data[y] = (1, y), (-1, x)
            a.check(data, count)
            layouts += 1
    print(layouts, "router layouts", dict(count))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    audit()
