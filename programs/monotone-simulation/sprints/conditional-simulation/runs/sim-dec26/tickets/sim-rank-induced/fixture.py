"""Actual active adjacency rows. S is joined to all active labels.
The remaining labels are isolated. All positions have shuffled full labels.
"""
from itertools import chain
from math import comb
from random import Random


def mask(vs):
    if isinstance(vs, range) and vs.step == 1:
        return ((1 << len(vs)) - 1) << vs.start
    return sum(1 << x for x in vs)


def members(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length()-1
        bits -= bit


def add(rows, i, j):
    assert i != j and not (rows[i] >> j & 1 or rows[j] >> i & 1)
    rows[i] |= 1 << j
    rows[j] |= 1 << i


def remove(rows, i, j):
    assert rows[i] >> j & rows[j] >> i & 1
    rows[i] ^= 1 << j
    rows[j] ^= 1 << i


def induced(rows, common):
    twice = sum((rows[i] & common).bit_count() for i in members(common))
    assert twice % 2 == 0
    return twice // 2


class Graph:
    def __init__(self, v, b, T, seed):
        d = self.d = 24*(v//(24*2048))
        assert d >= 24 and 16*b*T <= d
        self.b, self.T = b, T
        self.v, self.H = v, 66*d
        self.s = (v+1)//2 - self.H
        self.A = 704*d
        self.labels = list(range(v))
        Random(seed).shuffle(self.labels)
        self.base = comb(self.s, 2) + self.s*self.A
        self.r0, self.r1 = d//4, d//3
        self.r = r = self.r0
        self.rows = rows = [0]*self.A
        used = 0

        def take(k):
            nonlocal used
            used += k
            return range(used-k, used)

        self.main = [take(d) for _ in range(2)]
        self.rem = [take(16*d) for _ in range(4)]
        self.C = C = range(66*d)
        self.pref = pref = [[[take(2*d), take(2*d)] for _ in range(4)]
                            for _ in range(2)]
        self.cyc = cyc = [[take(d) for _ in range(9)] for _ in range(2)]
        self.prefix = prefix = range(66*d, 98*d)
        self.cyclic = cyclic = range(98*d, 116*d)
        self.help = range(66*d, 116*d)
        self.P, self.Q = take(d), take(d)
        self.private = [take(12*d-3) for _ in range(2)]
        self.bank = take(self.c(self.r1+1))
        self.var = self.bank[64*d:]
        self.stationary = self.bank[:64*d]
        self.free = {}
        self.support = {}
        self.spaces = []
        for items in [range(2*d, 66*d), prefix, cyclic,
                      chain(*self.private, self.bank)]:
            support = take(120*d)
            self.spaces.append(support)
            for x in items:
                self.support[x], self.free[x] = support, 0
        assert used <= 703*d and self.A + self.s + 386*d <= v
        self.isolated = range(used, self.A)

        def clique(group):
            bits = mask(group)
            for x in group:
                assert not rows[x] & bits
                rows[x] |= bits ^ (1 << x)

        def join(U, V):
            u, w = mask(U), mask(V)
            assert not u & w
            for x in U:
                assert not rows[x] & w
                rows[x] |= w
            for y in V:
                assert not rows[y] & u
                rows[y] |= u

        clique(C)
        join(prefix, cyclic)
        for g in range(4):
            for a in pref[0][g]:
                for z in pref[1][g]:
                    join(a, z)
            for i in (0, 1):
                for ll in pref[i][g]:
                    clique(ll)
                    join(ll, self.main[1-i])
                    for t in range(4):
                        if t != g:
                            join(ll, self.rem[t])
        for i in (0, 1):
            for j, ll in enumerate(cyc[i]):
                for t in range(4):
                    if j % 4 != t:
                        join(ll, self.rem[t])
            for p, a in enumerate(self.main[i]):
                for ll, rr in pref[i]:
                    join([a], ll[:d-p+r])
                    join([a], rr[:1+p+r])
                for bank in cyc[i]:
                    join([a], [bank[(p+j) % d] for j in range(r)])
            side = [self.P, self.Q][i]
            join(side, self.private[i])
            join(side, self.bank[:self.c()])
        for p, x in enumerate(self.P):
            join([x], [self.Q[(p+j) % d] for j in range(r)])

        # Start with all allowable initial edges, remove a prefix to hit E.
        first = self.bank[:self.c()]
        clique(first)
        self.forbidden = [(self.bank[2*i], self.bank[2*i+1]) for i in range(16*d)]
        for x, y in self.forbidden:
            remove(rows, x, y)
        for l in range(self.r0, self.r1+1):
            for t in range(b*T):
                path = self.positions(l, t)[:25]
                for x, y in zip(path, path[1:]):
                    remove(rows, x, y)
        bits = mask(first)
        cut = induced(rows, bits) - self.E()
        assert cut >= 0
        for x in first:
            upper = bits & rows[x] & (-1 << (x+1))
            if cut >= upper.bit_count():
                cut -= upper.bit_count()
                rows[x] ^= upper
                # Reverse rows are updated together just below.
            else:
                for y in list(members(upper))[:cut]:
                    remove(rows, x, y)
                cut = 0
                for y in first:
                    rows[y] &= ~mask(range(first.start, min(x, y)))
                break
        assert cut == 0 and induced(rows, bits) == self.E()
        for l in range(self.r0, self.r1+1):
            count = self.E(l+1)-self.E(l)-24*b*T
            width, extra = divmod(count, self.c(l))
            assert 0 <= width < 16
            start = self.c(l)
            join(self.bank[start:start+width], self.bank[:start])
            join([self.bank[start+width]], self.bank[:extra])

        # Build the initial support columns from prefix endpoints.
        events = {sp.start: [0]*(len(sp)+1) for sp in self.spaces}
        for x, sp in self.support.items():
            if x in self.stationary or x < 66*d:
                target = 116*d
            elif x in self.bank and x >= first.stop:
                l = r + 1 + (x-first.stop)//16
                target = self.D(l) - 2*d
            else:
                target = self.D()
            k = target-self.degree(x)
            assert 0 <= k <= len(sp)
            self.free[x] = k
            rows[x] |= mask(sp[:k])
            events[sp.start][0] |= 1 << x
            events[sp.start][k] ^= 1 << x
        for sp in self.spaces:
            bits = 0
            for j, y in enumerate(sp):
                bits ^= events[sp.start][j]
                assert rows[y] == 0
                rows[y] = bits
        self.start = self.weight()
        self.begin()

    def D(self, r=None):
        return 86*self.d+3+17*(self.r if r is None else r)

    def c(self, r=None):
        return self.H-2 + 8*(self.d+1+2*(self.r if r is None else r))

    def E(self, r=None):
        d, r = self.d, self.r if r is None else r
        w = d+1+2*r
        return (comb(self.H-2, 2)+8*((50*d-2)*w+comb(w, 2)
                - comb(d, 2)-(d+r)*(1+r))+4*w*w)

    def positions(self, r, t):
        u = self.d//8
        return [self.var[i*u+(t+i*(r-self.r0)) % u] for i in range(30)]

    def degree(self, x):
        return self.rows[x].bit_count()

    def fill(self, x, target):
        k = self.free[x]
        end = k + target-self.degree(x)
        assert k <= end <= len(self.support[x])
        for y in self.support[x][k:end]:
            add(self.rows, x, y)
        self.free[x] = end

    def weight(self):
        twice = sum(map(int.bit_count, self.rows))
        assert twice % 2 == 0
        return self.base+twice//2

    def begin(self):
        d = self.d
        assert self.start == self.weight()
        self.fresh = [set(range(d)) for _ in range(3)]
        self.j = 0
        for x in chain(*self.main, self.help, self.P, self.Q, *self.private,
                       self.bank[64*d:self.c()]):
            assert self.degree(x) == self.D()
        for x in chain(*self.rem, self.stationary):
            assert self.degree(x) == 116*d
        assert all(not self.rows[x] >> y & 1 for x, y in self.forbidden)
        assert induced(self.rows, mask(self.bank[:self.c()])) == self.E()
        assert max(map(int.bit_count, self.rows)) <= 256*d

    def central(self, side):
        return sorted(self.fresh[side].intersection(range(self.r, 2*self.r)))

    def pair(self, p):
        return self.P[p], self.Q[(p+self.r) % self.d]

    def new(self, i, p):
        return ([x for L, R in self.pref[i]
                 for x in (L[self.d-p+self.r], R[1+p+self.r])]
                + [bank[(p+self.r) % self.d] for bank in self.cyc[i]])

    def move(self, i, p):
        self.fresh[i].remove(p)
        if i < 2:
            for x in self.new(i, p):
                assert self.degree(x) == self.D()
                add(self.rows, self.main[i][p], x)
                self.fill(x, self.D()+17)
        else:
            a, b = self.pair(p)
            add(self.rows, a, b)
            for x in self.bank[self.c():self.c()+16]:
                add(self.rows, x, a)
                add(self.rows, x, b)

    def step(self, choices):
        for i, selected in enumerate(choices):
            assert len(set(selected)) == len(selected) == self.b
            assert set(selected) <= set(self.central(i))
            for t in selected:
                for p in (t-self.r, t, t+self.r):
                    self.move(i, p)
        for t in range(self.j*self.b, (self.j+1)*self.b):
            group = self.positions(self.r, t)
            assert all(self.degree(x) == self.D() for x in group)
            for x, y in zip(group[:24], group[1:25]):
                add(self.rows, x, y)
            for x in chain(group, *(p[20*t:20*t+20] for p in self.private)):
                self.fill(x, self.D()+17)
        self.j += 1
        assert self.weight() == self.start + 2999*self.b*self.j

    def complete(self):
        assert self.j == self.T
        for i in range(3):
            for p in sorted(self.fresh[i]):
                self.move(i, p)
        for x in chain(self.help, self.bank[64*self.d:self.c()], *self.private):
            self.fill(x, self.D()+17)
        self.start += 1461*self.d + 272*self.r - 24*self.b*self.T
        self.r += 1
        self.begin()
