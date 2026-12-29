"""Same NOT count with ordered room. Reuse interval.py through the last search bit."""
from itertools import product
from random import Random

from interval import Code, clampbit, extend, fold, ladder, test_raw


class Segments(Code):
    def __init__(self, t, lo, hi, pivots, h=None):
        self.t, self.h = t, t if h is None else h
        r = 1 << self.h
        self.n = n = 1 << t
        self.lo, self.hi = lo, hi
        self.pivots = list(map(self.clamp, pivots))
        self.I = [0]
        for x, y in zip(pivots, pivots[1:]):
            assert x <= y
            self.I.append(self.I[-1]+int(x != y))
        room = r-1-self.I[-1]
        assert room > 0
        self.d = ((16*t*n-1)//room).bit_length()
        self.span = r-(room+1)//2
        self.Q = self.span-self.A(hi)+self.A(lo)
        assert 16*self.Q >= 7*room
        self.a, self.b, self.W, self.m = [], [], [self.span], []
        for j in range(self.h):
            a = min(t, j+self.d)
            self.a.append(a)
            self.b.append(max(0, j-self.d-1))
            err = (2 << (t-a))-1 if a < t else 0
            w = self.W[j]//2+err
            assert w << (j+1) < r and w < self.W[j]
            self.W.append(w)
            self.m.append(self.W[j]-w)
            for i in range(1, self.b[-1]+1):
                assert (n >> (i+self.d)) > self.W[j]
        self.b.append(self.b[-1])
        assert self.W[-1] == 0

    def A(self, x):
        return super().A(x)-x+self.I[x]

    def pivot_answer(self, x, tail):
        return int(2*x+tail >= 2*self.pivots[x]+1)

    def finish(self, raw, virt, sup, paths, G, x, shared, out):
        def target(word, tail):
            if word < self.lo:
                return 0
            if word > self.hi:
                return int(bool(paths))
            tag = 2*G(word, self.h)+self.pivot_answer(word, tail)
            return int(any(tag >= 2*r+1 for r in paths))

        raw, virt = list(raw), list(virt)
        live, temp = {0}, []
        for i in range(self.t):
            if i >= len(sup):
                wires = sup+temp[len(sup):]
                raw.append(test_raw(i, x, shared, wires))
                virt.append(clampbit(self, i, raw, wires, live))
            temp.append(int(any(target(((2*f+1) << (self.t-1-i))-1, 1)
                                for f in live)))
            live = extend(live, virt[i], temp[i])
        wires = sup+temp[len(sup):]
        tail = fold(raw, wires, out | (shared & wires[-1]))
        terminal = int(any(target(word, tail) for word in live))
        return fold(virt, temp, terminal)


def partitions(n, start=0):
    if start == n:
        yield []
    for end in range(start+1, n+1):
        for pivot in range(start, end):
            for suffix in partitions(n, end):
                yield [pivot]*(end-start)+suffix


def small():
    cases = changed = edits = 0
    for t in (1, 2):
        n = 1 << t
        for pivots in partitions(n):
            if len(set(pivots)) == n:
                continue
            for lo in range(n):
                for hi in range(lo, n):
                    c = Segments(t, lo, hi, pivots)
                    for q in range(c.Q+1):
                        for x in product((0, 1), repeat=t):
                            for u, out in product((0, 1), repeat=2):
                                for mask in product((-1, 0, 1), repeat=t):
                                    _, wrong, answer = ladder(t, lo, hi, x, u, out,
                                                              q, mask, segments=c)
                                    edits += 1
                                    if max(mask) < 0:
                                        cases += 1
                                        changed += (not u and answer != out)
                                    else:
                                        assert wrong is None or answer == wrong
    print("small runs, honest, changed from unshared tail", edits, cases, changed)


def large():
    rng = Random(649)
    ordinary = faults = carry = 0
    for t in (4, 6, 11, 12):
        n = 1 << t
        for size in (1, 2, 4):
            pivots = []
            while len(pivots) < n:
                width = min(n-len(pivots), rng.randint(1, 2*size+1))
                pivots.extend([len(pivots)+rng.randrange(width)]*width)
            for lo, hi in ((0, n-1), (n//5, n-n//7), (n//3, n//3)):
                c = Segments(t, lo, hi, pivots)
                for _ in range(4):
                    x = rng.choices((0, 1), k=t)
                    shared, out = rng.choices((0, 1), k=2)
                    q = rng.randrange(c.Q+1)
                    normal = [-1]*t
                    goal, _, _ = ladder(t, lo, hi, x, shared, out, q, normal, segments=c)
                    ordinary += 1
                    carry += c.b[-1] > 0
                    for j in {0, t//2, t-1}:
                        mask = normal[:j]+[goal >> (t-1-j) & 1]+[0]*(t-1-j)
                        _, err, _ = ladder(t, lo, hi, x, shared, out, q, mask, segments=c)
                        assert err is not None
                        faults += 1
    print("sampled honest, faults, permanent before final pass", ordinary, faults, carry)
    assert carry > 0


def shorter():
    rng = Random(341)
    cases = corrupted = carry = 0
    for t, h in ((3, 1), (5, 3), (8, 5), (13, 12)):
        n, r = 1 << t, 1 << h
        for m in sorted({1, r//2, r-1}):
            bounds = [0]+sorted(rng.sample(range(1, n), m-1))+[n]
            pivots = []
            for a, b in zip(bounds, bounds[1:]):
                pivots.extend([rng.randrange(a, b)]*(b-a))
            for lo, hi in [(0, n-1), (n//4, 3*n//4)]:
                c = Segments(t, lo, hi, pivots, h)
                assert c.I[-1]+1 == m
                carry += c.b[-1] > 0
                for _ in range(3):
                    x = rng.choices((0, 1), k=t)
                    q = rng.randrange(c.Q+1)
                    u = rng.randrange(2)
                    goal, _, _ = ladder(t, lo, hi, x, u, 1, q, [-1]*h, segments=c)
                    cases += 1
                    j = rng.randrange(h)
                    mask = [-1]*j+[(goal >> (h-1-j)) & 1]+[0]*(h-1-j)
                    _, err, _ = ladder(t, lo, hi, x, u, 1, q, mask, segments=c)
                    assert err is not None
                    corrupted += 1
    print("shorter codes, edited shorter codes, layouts with reuse",
          cases, corrupted, carry)
    assert carry > 0


if __name__ == "__main__":
    small()
    large()
    shorter()
