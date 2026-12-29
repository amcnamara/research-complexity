"""Finite checks of exact rim recognition, mask reduction and helper use."""
from functools import cache
from itertools import product

from tiles import B, R, T, L, hits, one, tile

# (low X, low Y, geometric selector), including the vertical offset one.
RIGHT, LEFT, BOTTOM, TOP = FORMS = ((15, 8, 1), (0, 8, 0), (7, 1, 0), (7, 0, 1))
CENTER = (7, 6, 0)


class Family:
    def __init__(self, n):
        self.n = n
        self.rows = range(n)
        self.shifts = [(i, (i + 1) % n) for i in self.rows]
        self.chords = [(i, (i + 2) % n) for i in range((n + 1) // 2)]
        self.diag = [(i, i) for i in self.rows]
        self.edges = self.shifts + self.chords + self.diag
        self.M = len(self.edges)
        self.N = 1 << self.M
        self.weights = {e: 1 << k for k, e in enumerate(reversed(self.edges))}
        self.pivots = [next(e for e in self.edges if e[1] == i and e[0] != 0)
                       for i in self.rows]
        self.off = [[e for e in self.shifts + self.chords if e[0] == i] for i in self.rows]
        # In the all-one diagonal case the right layer forces these labels.
        v = self.layer(tuple(int(i != 0) for i in self.rows), 1)
        self.top_mask = v ^ (v + 1)
        self.flags = tuple(int(i == 0) for i in self.rows)

    def bit(self, x, e):
        return int(bool(x & self.weights[e]))

    def pack(self, fn):
        return sum(self.weights[i, j] * fn(i, j) for i, j in self.edges)

    def layer(self, labels, shore):
        return self.pack(lambda i, j: labels[(i, j)[shore]] ^ (i == 0))

    def S(self, x):
        return self.pack(lambda i, j: (i == 0) ^ self.bit(x, (j, j)))

    def P(self, y):
        return self.pack(lambda i, j: self.bit(y, self.pivots[i]))

    def references(self):
        # Use the original proposals and actual one-sided tiles, without the scan.
        assert self.P(0) == 0 and self.S(0) and self.P(self.S(0)) == 0
        left, right = set(), set()
        for u in product(range(2), repeat=self.n):
            q = tuple(a ^ b for a, b in zip(u, self.flags))
            x, y = self.layer(u, 0), self.layer(q, 1)
            assert self.S(x) == y and self.P(y) == x
            assert (x < y) == (x >> (self.M-self.n) < y >> (self.M-self.n))
            left.add(x)
            right.add(y)
        endpoints = (left ^ right) - {0}
        assert len(endpoints) == (2 << self.n) - 5
        expected = set()
        for v in range(2 * self.N):
            inc = self.S(self.P(v)) == v
            out = self.P(self.S(v)) == v
            assert inc == (v in right) and out == (v in left)
            if not v or inc == out:
                continue
            side = (B if self.P(v) < v else T) if inc else (R if v < self.S(v) else L)
            [(x, y, o, s)] = hits(tile(one(side, int(inc)-int(out)), False))
            assert s == int(inc)-int(out) and v + (y+1)//16 < self.N
            expected.add(((x, (y+1) % 16, o), v, v + (y+1)//16))
        assert {v for _, v, _ in expected} == endpoints
        return expected, endpoints

    @cache
    def mask(self, tau, x):
        return self.pack(lambda i, j: int(i != j and not tau) * self.bit(x, (j, j)))

    def scan(self, form, x, y):
        # On transformed payloads, with high prefixes verified separately.
        if form not in FORMS:
            return False
        tau = form[1] >> 3
        top = form == TOP
        lt = form in (RIGHT, BOTTOM)
        first = prev = cmp = None
        nz = vary = False
        good = equal_off = ones = fixed = True
        inc = 0  # 0 equal so far, 1 increment seen, 2 dead
        for i in self.rows:
            e = (i, i)
            dx, dy = self.bit(x, e), self.bit(y, e)
            nz |= dx == 1
            ones &= dx == 1
            u = dx ^ ((i == 0) and tau)
            if i == 0:
                first = u
            else:
                vary |= dx != (first ^ tau ^ 1)
                if cmp is None and prev != u:
                    cmp = (prev ^ (i == 1)) < (u ^ (i == 1))
            prev = u
            if inc == 0:
                inc = 0 if dx == dy else (1 if dy else 2)
            elif (dx, dy) != (1, 0):
                inc = 2
            fixed &= (dx ^ dy) == self.bit(self.top_mask, e)
            for e in self.off[i]:
                _, j = e
                ax, ay = self.bit(x, e), self.bit(y, e)
                good &= ax == (dx if tau else ((i == 0) ^ (j == 0)))
                equal_off &= ax == ay
                fixed &= (ax ^ ay) == self.bit(self.top_mask, e)
        if cmp is None:
            assert prev != (first ^ 1)
            cmp = prev < (first ^ 1)
        pair = (fixed if ones else (inc == 1 and equal_off)) if top else (
            inc == 0 and equal_off)
        return bool(good and vary and (not tau or nz) and cmp == lt and pair)

    def shifts16(self):
        for shore in range(2):
            yield [(RIGHT if shore == 0 else BOTTOM,
                    self.pack(lambda i, j: (t >> (i, j)[shore]) & 1))
                   for t in range(8)]


def small():
    f = Family(3)
    expected, endpoints = f.references()
    seen = set()
    left, right = f.shifts16()
    assert len(f.weights) == 8
    for x, y in product(range(f.N), repeat=2):
        for form in FORMS:
            z = f.mask(form[1] >> 3, x)
            assert f.mask(form[1] >> 3, x ^ z) == z
            if f.scan(form, x ^ z, y ^ z):
                seen.add((form, x, y))
        a = any((tag, x ^ z, y ^ z) in expected for tag, z in left)
        b = any((tag, x ^ z, y ^ z) in expected for tag, z in right)
        assert ((a != b) and x != 0) == (x == y and x in endpoints)
    assert seen == expected
    assert sum(form in FORMS for form in product(range(16), range(16), range(2))) == 4
    print('rim scans', 4 * f.N**2, 'mask tests', f.N**2, 'answers', len(seen))


def larger():
    for n in range(4, 7):
        f = Family(n)
        expected, _ = f.references()
        for form, x, y in expected:
            z = f.mask(form[1] >> 3, x)
            assert f.scan(form, x ^ z, y ^ z)
            for k in range(f.M):
                assert not f.scan(form, x ^ z, y ^ z ^ (1 << k))
        assert {tag for tag, _, _ in expected} == set(FORMS)
        print('n', n, 'proposal words', 2 * f.N, 'answers and vertical flips',
              len(expected) * (1+f.M))


def helpers():
    f = Family(3)
    updates = [(side, e) for side in (0, 1) for e in f.shifts + f.chords]
    for depth in range(3):
        p = next(p for p in range(1, 2*f.M+1) if p**(depth+1) >= 2*f.M)
        parents = []
        leaves = [0]
        for _ in range(depth):
            new = []
            for j in leaves:
                for _ in range(p):
                    parents.append(j)
                    new.append(len(parents))
            leaves = new

        def shear(data, controls):
            out = list(data)
            for k, (side, e) in enumerate(updates):
                if not controls[leaves[k//p]] and f.bit(data[0], (e[1], e[1])):
                    out[side] ^= f.weights[e]
            return out

        for raw in product(range(2), repeat=len(parents)+1):
            enc = [raw[0]]
            for j, parent in enumerate(parents):
                enc.append(raw[j+1] ^ enc[parent])
            dec = [enc[0]] + [enc[j+1] ^ enc[t] for j, t in enumerate(parents)]
            assert tuple(dec) == raw
            assert (len(set(enc)) == 1) == (not any(raw[1:]))
            data = [37, 143]
            assert shear(shear(data, enc), enc) == data
            if not any(raw[1:]):
                assert shear(data, enc) == [v ^ f.mask(raw[0], data[0]) for v in data]
        print('depth', depth, 'arity', p, 'control words', 2**(1+len(parents)))


if __name__ == '__main__':
    small()
    larger()
    helpers()
