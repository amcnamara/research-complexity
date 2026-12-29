"""Finite checks of the two cutoff modes on printed locality-two records."""
from itertools import product
from collections import Counter


def const(b):
    return ((), str(b))


def copy(i, table="01"):
    return ((i,), table)


def pair(i, j, table="0001"):
    assert i != j
    return ((i, j), table)


def value(row, x):
    names, table = row
    ix = 0
    for i in names:
        ix = 2 * ix + x[i]
    return int(table[ix])


def encode(rows):
    m = len(rows)
    w = m.bit_length()
    out = []
    for names, table in rows:
        assert len(set(names)) == len(names) <= 2
        assert len(table) == 1 << len(names)
        assert all(0 <= i < m for i in names)
        out.append(format(len(names), "02b"))
        out.extend(format(x+1, f"0{w}b") for x in names + (-1,) * (2-len(names)))
        out.append(table.ljust(4, "0"))
    bits = "".join(out)
    assert len(bits) == m * (6+2*w)
    return bits


def decode(bits, m):
    w = m.bit_length()
    rows = []
    for i in range(0, len(bits), 6+2*w):
        b = bits[i:i+6+2*w]
        arity = int(b[:2], 2)
        names = tuple(int(b[k:k+w], 2)-1 for k in range(2,2+arity*w,w))
        rows.append((names,b[2+2*w:2+2*w+(1<<arity)]))
    assert len(rows) == m and encode(rows) == bits
    return rows


class Family:
    def __init__(self, r, u, pad):
        assert r >= 2 and u >= 1
        self.r, self.u, self.L = r, u, 2*r
        self.n = u*r
        K = 1 << self.L
        self.K = K
        self.clock = list(range(K, K+self.L))
        self.slots = [(K+self.L+2*i, K+self.L+2*i+1) for i in range(u+2)]
        self.m = K+self.L+2*(u+2)+pad
        odd = sum(1 << (2*j) for j in range(r))
        # Internal indices are zero-based. Printed labels are one-based.
        self.idx = {odd: 0, 0: (1 << r)-1}
        for j in range(r):
            self.idx[3 << (2*j)] = (1 << r)+(1 << j)-1
        free = iter(sorted(set(range(K))-set(self.idx.values())))
        for h in range(K):
            if h not in self.idx:
                self.idx[h] = next(free)
        assert set(self.idx.values()) == set(range(K))
        self.controls = sorted(self.idx, key=int.bit_count)

    def control(self, h, succ):
        if not h:
            return const(0)
        one = h & (-h)
        rest = h ^ one
        t = self.clock
        if not rest:
            j = one.bit_length()-1
            if succ:
                return copy(t[0], "10") if j == 0 else pair(t[j-1], t[j], "0010")
            if j+1 == self.L:
                return const(0)
            return copy(t[j+1]) if j+2 == self.L else pair(t[j+1], t[j+2], "0010")
        if succ:
            a = self.idx[rest >> 1]
            return pair(t[0], a, "1101") if one == 1 else pair(self.idx[one >> 1], a, "0111")
        return pair(self.idx[(one*2) % self.K], self.idx[(rest*2) % self.K], "0111")

    def half(self, succ, choice, horizon):
        t = self.clock
        out = [const(0)] * self.m
        for h in self.idx:
            out[self.idx[h]] = self.control(h, succ)
            for k in out[self.idx[h]][0]:
                if k < self.K:
                    assert self.inverse[k].bit_count() < h.bit_count()
                else:
                    assert k in t
        for j,k in enumerate(t):
            if succ:
                out[k] = (const(1) if j == 0 else copy(t[0]) if j == 1
                          else pair(t[j-1], t[j-2]))
            elif j+1 < self.L:
                out[k] = copy(t[j+1])
        for i,(z,w) in enumerate(self.slots[:-2]):
            h = 3 << (2*(choice % self.r)) if choice is not None and choice//self.r == i else 0
            if succ:
                out[z] = pair(self.idx[h], w, "0010")
            else:
                out[w] = pair(self.idx[h], z)
        (z,w),(a,b) = self.slots[-2:]
        if succ:
            out[z] = pair(t[2*horizon-1], w, "0010")
            out[a] = copy(b)
        else:
            out[w] = copy(z)
            if horizon < self.r:
                out[b] = pair(t[2*horizon], a, "0010")
        return decode(encode(out), self.m)

    def pin(self, succ, choice):
        i,j = divmod(choice, self.r)
        width = self.m.bit_length()
        row = self.slots[i][0 if succ else 1]
        return row*(6+2*width)+2+width-1-j

    def prepare(self):
        self.inverse = {v:k for k,v in self.idx.items()}
        self.choices = [None] + list(range(self.n))
        self.halves = {}
        for s in (False,True):
            for H in range(1,self.r+1):
                base = encode(self.half(s, None, H))
                for choice in self.choices:
                    rows = self.half(s,choice,H)
                    raw = encode(rows)
                    changed = [k for k,(i,j) in enumerate(zip(base,raw)) if i != j]
                    if choice is not None:
                        assert changed == [self.pin(s, choice)] and base[changed[0]] == "0"
                    self.halves[s,choice,H] = rows
        S,P = self.halves[True,None,self.r], self.halves[False,None,self.r]
        # Test all malformed clock inputs too.
        for bits in product((0,1),repeat=self.L):
            tail = [0]*self.m
            for i,x in zip(self.clock,bits):
                tail[i] = x
            head = [value(row,tail) for row in S]
            ok = tuple(value(P[i],head) for i in self.clock) == bits
            assert ok == (bits[-1] == 0 and bits == tuple(sorted(bits,reverse=True)))

    def edges(self, S, P):
        # Clocks and controls are forced first. Each slot sees only the
        # forced data and itself, so Cartesian products exhaust the rest.
        for k in range(self.L):
            x, y = [0]*self.m, [0]*self.m
            for j,q in enumerate(self.clock):
                x[q], y[q] = int(j<k), int(j<=k)
            for h in self.controls:
                i = self.idx[h]
                x[i],y[i] = value(P[i],y),value(S[i],x)
                assert x[i] == (int(bool(h & (1 << (k-1)))) if k else 0)
                assert y[i] == (h >> k & 1)
            for z,w in self.slots:
                matches = []
                for a,b in product((0,1),repeat=2):
                    x[z],x[w] = a,b
                    y[z],y[w] = value(S[z],x),value(S[w],x)
                    if (value(P[z],y),value(P[w],y)) == (a,b):
                        matches.append((a,b,y[z],y[w]))
                assert len(matches) <= 1
                if not matches:
                    break
                x[z],x[w],y[z],y[w] = matches[0]
            else:
                assert all(value(row,x)==b for row,b in zip(S,y))
                assert all(value(row,y)==a for row,a in zip(P,x))
                yield (tuple(x),tuple(y))

    def check(self):
        self.prepare()
        totals = Counter()
        actual = {}
        for a,b in product(range(1,self.r+1), repeat=2):
            for X,Y in product(self.choices,repeat=2):
                h = min(a,b)
                if X is not None and X % self.r + 1 < h:
                    continue
                S, P = self.halves[True,X,a], self.halves[False,Y,b]
                edges = list(self.edges(S,P))
                source = (0,)*self.m
                assert edges[0][0] == source and edges[0][1] != source
                assert all(not value(row,source) for row in P)
                assert all(u[1]==v[0] for u,v in zip(edges, edges[1:]))
                end = edges[-1][1]
                hit = int(X is not None and X == Y and X % self.r + 1 == h)
                assert len(edges)==2*h-hit and end[0]==hit
                # Primary subpromise requires a chosen column equal to h
                # whenever X=Y is nonempty.
                if X is not None and X==Y and X % self.r + 1 != h:
                    totals['outside'] += 1
                    continue
                assert hit == int(X is not None and X==Y)
                actual[X,a,Y,b] = end[0]
                totals['red' if hit else 'blue'] += 1
        # Both fixed-helper singleton families are pairwise separated
        # by one common input of the other party.
        for i in range(self.n):
            h = i % self.r + 1
            for j in self.choices:
                if i==j:
                    continue
                if j is None or j % self.r+1 >= h:
                    assert actual[i,self.r,i,h] != actual[j,self.r,i,h]
                assert actual[i,h,i,self.r] != actual[i,h,j,self.r]
        print(self.r,self.u,self.n,self.m,dict(totals))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for params in ((2,2,0),(2,3,3),(3,3,0),(4,1,2)):
        Family(*params).check()
