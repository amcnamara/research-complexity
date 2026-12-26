"""Construct the graph at the first used block and check all weight formulas.
Universal vertices are implicit. All other adjacencies are actual bit sets.
"""
from itertools import chain
from math import comb
from random import Random


def bits(vertices):
    return sum(1 << i for i in vertices)


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask -= bit


def add(rows, a, b):
    assert a != b and not (rows[a] >> b & 1 or rows[b] >> a & 1)
    rows[a] |= 1 << b
    rows[b] |= 1 << a


def erase(rows, a, b):
    assert rows[a] >> b & 1 and rows[b] >> a & 1
    rows[a] ^= 1 << b
    rows[b] ^= 1 << a


class Graph:
    def __init__(self, v, seed):
        d = self.d = v // 512
        self.v = v
        self.h, self.H = (v+1)//2, 24*d
        self.s = self.h - self.H
        self.rem_degree = self.h + 4*d-1
        self.labels = list(range(v))
        Random(seed).shuffle(self.labels)
        self.base = comb(self.s, 2) + self.s*(v-self.s)
        self.r = r = (d+3)//4
        self.rows = rows = [0] * (v-self.s)
        pool = iter(range(len(rows)))

        def take(k):
            return [next(pool) for _ in range(k)]

        self.A = [take(d) for _ in range(2)]
        self.rem = [take(11*d) for _ in range(2)]
        self.C = C = sum(self.A + self.rem, [])
        self.L, self.R = [[take(2*d) for _ in range(2)] for _ in range(2)]
        self.Z = [[take(d) for _ in range(3)] for _ in range(2)]
        L, R = sum(self.L, []), sum(self.R, [])
        Z = list(chain.from_iterable(sum(self.Z, [])))
        self.helpers = L + R + Z
        self.P, self.Q = take(d), take(d)
        self.private = [take(3*d) for _ in range(2)]
        self.static = take(22*d)
        self.main = take(2*d-2)
        self.bound = take(6*d+2)
        self.common = self.static + self.main + self.bound
        self.bank = sum(self.private, []) + self.common
        self.support, self.used = {}, {}
        for group in [L, R, Z, self.bank]:
            extra = take(36*d)
            for x in group:
                self.support[x], self.used[x] = extra, 0
        assert next(pool) == 220*d

        def join(first, second):
            a, b = bits(first), bits(second)
            assert not a & b
            for i in first:
                assert not rows[i] & b
                rows[i] |= b
            for j in second:
                assert not rows[j] & a
                rows[j] |= a

        core = bits(C)
        for i in C:
            rows[i] = core ^ (1 << i)
        join(L, R + Z)
        join(self.rem[0], L)
        join(self.rem[1], R)
        for i in (0, 1):
            join(self.A[i], self.L[1-i] + self.R[1-i])
            for p, a in enumerate(self.A[i]):
                join([a], self.L[i][:d-p+r] + self.R[i][:1+p+r])
                for bank in self.Z[i]:
                    join([a], [bank[(p+l) % d] for l in range(r)])
            join((self.P, self.Q)[i], self.private[i] + self.common[:26*d+4*r])
        for p, a in enumerate(self.P):
            join([a], [self.Q[(p+l) % d] for l in range(r)])
        for x in self.helpers + self.var() + sum(self.private, []):
            self.fill(x, self.D())
        for x in self.static:
            self.fill(x, self.rem_degree)
        for l in range(r+1, d+1):
            for x in self.common[26*d+4*(l-1):26*d+4*l]:
                self.fill(x, self.D(l)-2*d)
        self.begin()

    def D(self, r=None):
        return self.h + 5*self.d + 5*(self.r if r is None else r)

    def var(self):
        return self.main + self.bound[:2*self.d+2+4*self.r]

    def deg(self, x):
        return self.s + self.rows[x].bit_count()

    def fill(self, x, target):
        lo = self.used[x]
        hi = lo + target - self.deg(x)
        assert lo <= hi <= 36*self.d
        for a in self.support[x][lo:hi]:
            add(self.rows, a, x)
        self.used[x] = hi

    def weight(self):
        return self.base + sum(map(int.bit_count, self.rows))//2

    def formula(self):
        d, s, r = self.d, self.s, self.r
        return (self.base + comb(self.H, 2) + 14*d*(self.D()-s) - 40*d*d
                + d*r + 22*d*(self.rem_degree-s) + (10*d+4*r)*(self.D()-s)
                + 4*sum(self.D(l)-s-2*d for l in range(r+1, d+1)))

    def begin(self):
        self.j = 0
        self.start = self.formula()
        assert self.start == self.weight()
        self.left = [set(range(self.d)) for _ in range(3)]
        for z in self.helpers + self.var() + sum(self.private + self.A, []) + self.P + self.Q:
            assert self.deg(z) == self.D()
        assert all(self.deg(z) == self.rem_degree for z in self.static + sum(self.rem, []))
        assert max(map(int.bit_count, self.rows)) <= 36*self.d

    def central(self, side):
        return sorted(self.left[side].intersection(range(self.r, 2*self.r)))

    def pair(self, p):
        return self.P[p], self.Q[(p+self.r) % self.d]

    def new(self, i, p):
        return ([self.L[i][self.d-p+self.r], self.R[i][1+p+self.r]]
                + [bank[(p+self.r) % self.d] for bank in self.Z[i]])

    def move(self, i, p):
        self.left[i].remove(p)
        if i == 2:
            a, b = self.pair(p)
            add(self.rows, a, b)
            k = 26*self.d + 4*self.r
            for x in self.common[k:k+4]:
                add(self.rows, a, x)
                add(self.rows, b, x)
        else:
            for j, x in enumerate(self.new(i, p)):
                assert self.deg(x) == self.D()
                add(self.rows, self.A[i][p], x)
                self.fill(x, self.D() + (4 if j < 2 else 5))

    def step(self, choices):
        b = len(choices[0])
        for i, slots in enumerate(choices):
            assert len(set(slots)) == len(slots) == b
            assert set(slots) <= set(self.central(i))
            for t in slots:
                for p in (t-self.r, t, t+self.r):
                    self.move(i, p)

        def promote(bank, start, count, delta):
            assert start + count <= len(bank)
            for z in bank[start:start+count]:
                assert self.deg(z) == self.D()
                self.fill(z, self.D()+delta)

        m = self.j*b
        promote(self.main, 6*m, 6*b, 5)
        promote(self.bound[:2*self.d+2+4*self.r], 6*m, 6*b, 4)
        for bank in self.private:
            promote(bank, 5*m, 2*b, 5)
            promote(bank, 5*m+2*b, 3*b, 4)
        self.j += 1
        assert self.weight() == self.start + 263*b*self.j

    def finish_block(self):
        for i in range(3):
            for p in sorted(self.left[i]):
                self.move(i, p)
        for z in self.helpers + self.var() + sum(self.private, []):
            self.fill(z, self.D()+5)
        self.r += 1
        assert self.formula() == self.start + 129*self.d + 20*(self.r-1)
        self.begin()
