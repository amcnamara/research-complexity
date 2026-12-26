"""Construct the graph of graphs.md. All nonsupply component rows are explicit.
The four low sets and four high sets are stored by independent twin classes.
Supply incidences are exact prefixes. S and inactive labels are implicit.
"""
from itertools import chain
from math import comb
from random import Random


def mask(vs):
    if isinstance(vs, range) and vs.step == 1:
        return ((1 << len(vs))-1) << vs.start
    return sum(1 << x for x in vs)


def members(bits):
    while bits:
        one = bits & -bits
        yield one.bit_length()-1
        bits -= one


class Fixture:
    def __init__(self, d, b, T, odd, seed):
        assert d % 24 == 0 and d >= 48 and 48*b*T <= d
        self.d, self.b, self.T = d, b, T
        self.v, self.H = 16384*d+odd, 66*d
        assert 24*(self.v//(24*16384)) == d
        self.s = (self.v+1)//2-self.H
        self.B, self.M = 256*d, 372*d
        self.A = 3304*d
        assert self.v-self.A-self.s >= 4954*d
        self.r0, self.r1 = d//4, 7*d//24
        self.r = self.r0
        self.I = range(3*d//8, 5*d//12)
        self.J = range(15*d//24, 17*d//24)
        self.N = 232*d
        self.labels = Random(seed).sample(range(self.v), self.N)
        end = 0

        def take(n):
            nonlocal end
            end += n
            return range(end-n, end)

        self.main = [take(d), take(d)]
        self.rem = [take(16*d) for _ in range(4)]
        self.C = range(self.H)
        self.pref = [[[take(2*d), take(2*d)] for _ in range(4)] for _ in range(2)]
        self.cyc = [[take(d) for _ in range(9)] for _ in range(2)]
        assert end == 116*d
        self.stat = [take(16*d) for _ in range(4)]
        self.dummy = [take(d-1), take(d-1)]
        self.Z = range(116*d, end)
        self.main += [take(d), take(d)]
        self.pref += [[[take(2*d), take(2*d)] for _ in range(4)] for _ in range(2)]
        self.cyc += [[take(d) for _ in range(8)] for _ in range(2)]
        self.single = take(2)
        assert end == self.N

        self.low = [take(4), take(4), take(1), take(1)]
        self.high = take(4)
        self.mass = [1]*self.N + [self.B//4]*8 + [self.B]*6
        assert len(self.mass) == end and sum(self.mass)+1024*d == self.A
        self.oldbits = (1 << self.N)-1
        self.memo = {0: 0}
        self.rows = [0]*end
        self.supply = [0]*end
        self.side = [1]*end
        self.fixed = set(chain(*self.main))
        self.top = set(chain(*self.rem, *self.stat, self.high))

        self.clique(self.C)
        self.clique(self.Z)
        self.forbid = tuple(self.dummy[0][-2:])
        self.remove(*self.forbid)
        for i in range(4):
            opposite = i ^ 1
            for g, (L, R) in enumerate(self.pref[i]):
                for group in (L, R):
                    self.clique(group)
                    for x in group:
                        self.side[x] = 0
                    self.join(group, self.main[opposite])
                    if i >= 2:
                        self.join(group, self.dummy[1-(i-2)])
                    for j, rem in enumerate(self.rem if i < 2 else self.stat):
                        if j != g:
                            self.join(group, rem)
                if i % 2 == 0:
                    for a in (L, R):
                        for z in self.pref[opposite][g]:
                            self.join(a, z)
                if i < 2:
                    for bank in self.cyc[0]+self.cyc[1]:
                        self.join(L, bank)
                        self.join(R, bank)
                    self.join(L, [self.low[opposite][g]])
                    self.join(R, [self.low[opposite][g]])
            if i < 2:
                for j, bank in enumerate(self.cyc[i]):
                    for g, rem in enumerate(self.rem):
                        if j % 4 != g:
                            self.join(bank, rem)
            else:
                self.join(self.main[i], self.Z)
                self.join(self.main[i], [self.single[i-2]])
            for p, x in enumerate(self.main[i]):
                self.join([x], self.low[i] if self.eligible(i, p) else [self.high[i]])
                for L, R in self.pref[i]:
                    for who in self.copies(i, p):
                        self.join([who], L[:d-p+self.r])
                        self.join([who], R[:1+p+self.r])
                for bank in self.cyc[i]:
                    self.join([x], [bank[(p+k) % d] for k in range(self.r)])
        for i in (2, 3):
            for g, (_, R) in enumerate(self.pref[i]):
                u = self.pref[i ^ 1][g][0][0]
                for y in R:
                    self.remove(y, u)
        for p, x in enumerate(self.main[2]):
            self.join([x], [self.main[3][(p+k) % d] for k in range(self.r)])
        self.correct(0, 8*self.r+9)
        for x in range(end):
            self.fill(x, self.M if x in self.top else self.D())
        self.start = self.weight()
        self.sync()

    def size(self, bits):
        if bits <= self.oldbits:
            return bits.bit_count()
        extra = bits >> self.N
        if extra not in self.memo:
            self.memo[extra] = sum(self.mass[self.N+i]-1 for i in members(extra))
        return bits.bit_count()+self.memo[extra]

    def add(self, x, y):
        assert x != y and not ((self.rows[x] >> y | self.rows[y] >> x) & 1)
        self.rows[x] |= 1 << y
        self.rows[y] |= 1 << x

    def remove(self, x, y):
        assert self.rows[x] >> y & self.rows[y] >> x & 1
        self.rows[x] ^= 1 << y
        self.rows[y] ^= 1 << x

    def join(self, A, B):
        a, b = mask(A), mask(B)
        assert not a & b
        for x in A:
            assert not self.rows[x] & b
            self.rows[x] |= b
        for y in B:
            assert not self.rows[y] & a
            self.rows[y] |= a

    def clique(self, group):
        bits = mask(group)
        for x in group:
            assert not self.rows[x] & bits
            self.rows[x] |= bits ^ (1 << x)

    def eligible(self, i, p):
        return p in (self.I if i < 3 else self.J)

    def copies(self, i, p):
        owners = [self.main[i][p]]
        if i >= 2 and p:
            owners.append(self.dummy[i-2][p-1])
        return owners

    def correct(self, start, end):
        for t in range(start, end):
            i, j = divmod(t, self.d//4)
            assert i < self.d//4
            self.add(self.pref[2][0][0][i], self.pref[2][1][0][j])

    def D(self):
        return self.B+86*self.d+3+17*self.r

    def degree(self, x):
        return self.size(self.rows[x])+self.supply[x]

    def fill(self, x, target):
        if x in self.fixed:
            assert self.degree(x) == target
        else:
            k = target-self.size(self.rows[x])
            assert 166*self.d <= k <= 512*self.d and self.supply[x] <= k
            self.supply[x] = k

    def weight(self):
        twice = sum(w*(self.size(row)+2*k) for w, row, k in
                    zip(self.mass, self.rows, self.supply))
        assert twice % 2 == 0
        return comb(self.s, 2)+self.s*self.A+(512*self.d)**2+twice//2

    def sync(self):
        self.j = 0
        self.used = [set() for _ in range(4)]
        assert self.start == self.weight()
        assert all(self.degree(x) == (self.M if x in self.top else self.D())
                   for x in range(len(self.rows)))
        a, b = self.forbid
        assert not self.rows[a] >> b & 1

    def central(self, i):
        return [p for p in self.I if p not in self.used[i]]

    def pair(self, p):
        return self.main[2][p], self.main[3][(p+self.r) % self.d]

    def new(self, i, p):
        return ([x for L, R in self.pref[i]
                 for x in (L[self.d-p+self.r], R[1+p+self.r])]
                + [bank[(p+self.r) % self.d] for bank in self.cyc[i]])

    def move(self, i, p):
        assert p not in self.used[i]
        self.used[i].add(p)
        owners = self.copies(i, p)
        for j, x in enumerate(self.new(i, p)):
            assert self.degree(x) == self.D()
            for who in owners if j < 8 else owners[:1]:
                self.add(who, x)
            self.fill(x, self.D()+17)
        for who in owners:
            self.fill(who, self.D()+17)

    def slot(self, i, p):
        if i == 2:
            self.add(*self.pair(p))
            self.move(3, (p+self.r) % self.d)
        self.move(i, p)

    def step(self, chosen):
        for i, group in enumerate(chosen):
            assert len(set(group)) == len(group) == self.b
            assert set(group) <= set(self.central(i))
            for t in group:
                for p in (t-self.r, t, t+self.r):
                    assert 0 < p and p+self.r < self.d
                    self.slot(i, p)
        self.j += 1
        assert self.weight() == self.start+3423*self.b*self.j

    def complete(self):
        assert self.j == self.T
        for i in range(3):
            for p in range(self.d):
                if p not in self.used[i]:
                    self.slot(i, p)
        self.correct(8*self.r+9, 8*self.r+17)
        for x in range(len(self.rows)):
            if x not in self.top:
                self.fill(x, self.D()+17)
        self.start += 19093*self.d+8
        self.r += 1
        self.sync()
