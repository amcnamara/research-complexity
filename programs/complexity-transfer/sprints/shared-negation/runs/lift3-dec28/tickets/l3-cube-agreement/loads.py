"""Exercise nonuniform marginal schedules and physical traversal charges."""
from collections import Counter
from math import log2
from random import Random

from delay import check
from interval import Code


def sizes(mass, total, t):
    # A finite value exceeding every index implements infinite length here.
    return [4+((total-1)//mass[i]).bit_length() if mass[i] else 2*t+10
            for i in range(t+1)]


class Weighted(Code):
    def __init__(self, t, w):
        self.t, self.h, self.n = t, t+1, 1 << t
        self.span = 3*self.n//2
        self.lo, self.hi = 0, self.n-1
        self.p, self.r = Counter(), Counter()
        for (i, l), count in w.items():
            assert 1 <= i <= l < t
            self.p[i] += count
            self.r[l] += count
        self.total = sum(w.values())
        E = sizes(self.p, self.total, t)
        D = sizes(self.r, self.total, t)
        self.v = [1+min(E[k]+k-i for k in range(i, t+1)) for i in range(t+1)]
        self.end = [min(self.h, i+self.v[i]+1) for i in range(t+1)]
        assert self.end[1:] == sorted(self.end[1:])
        self.a = [min([t]+[l for l in range(1, t) if j <= l-D[l]])
                  for j in range(self.h)]
        self.b = [sum(e <= j for e in self.end[1:]) for j in range(self.h+1)]
        assert self.a == sorted(self.a) and self.b[-1] == t
        self.Q = self.span-self.A(self.hi)
        assert 16*self.Q > 7*self.n
        self.m, self.W = [], [self.span]
        for j, a in enumerate(self.a):
            assert self.b[j] <= a
            err = (2 << (t-a))-1 if a < t else 0
            self.W.append(self.W[j]//2+err)
            self.m.append(self.W[j]-self.W[j+1])
            assert self.m[j] > 0 and self.W[j+1] << (j+1) < 2*self.n
        assert self.W[-1] == 0
        for i in range(1, t+1):
            assert 1+((self.n >> i) >> self.v[i]) > self.W[self.end[i]]
        assert sum(1 << (t-i-v) for i, v in enumerate(self.v)
                   if i and t >= i+v) <= self.n//16
        cost = 0
        for i, l in w:
            n = sum(b < i and l < a for b, a in zip(self.b, self.a))
            start = next(j for j, a in enumerate(self.a) if a > l)
            assert n == max(0, self.end[i]-start)
            assert n <= max(0, E[i]+D[l]+1-(l-i))
            li = log2(self.total/self.p[i])
            ll = log2(self.total/self.r[l])
            assert n <= max(0, li+ll+11-(l-i))+1e-10
            cost += w[i, l]*n
        self.copies = cost

    def A(self, x):
        return x+sum(((self.n >> i) >> self.v[i])*(x >> (self.t-i))
                     for i in range(1, self.t+1))


def main():
    cases = cells = charges = sampled = avoided = 0
    rng = Random(7183)
    for t in range(2, 6):
        slots = [(i, l) for l in range(1, t) for i in range(1, l+1)]
        for mask in range(1, 1 << len(slots)):
            w = {slot: 1+rng.randrange(20) for k, slot in enumerate(slots)
                 if (mask >> k) & 1}
            c = Weighted(t, w)
            cases += 1
            charges += len(w)
            if t < 5 or mask % 101 == 0:
                z = [[c.history(x, q, c.h) for q in range(c.Q+1)] for x in range(c.n)]
                check(t, c.Q+1, c.h, z, c)
                cells += c.n*(c.Q+1)
    print("small loads, charged groups, code cells", cases, charges, cells)
    cases = charges = 0
    for t in (11, 24, 32, 64):
        sets = [{(i, i): 1 for i in range(1, t)},
                {(i, i): 1 << i for i in range(1, t)}, {(1, t-1): 1}]
        for _ in range(20):
            w = {}
            for _ in range(2*t):
                i = rng.randrange(1, t)
                w[i, rng.randrange(i, t)] = rng.randrange(1, 1000)
            sets.append(w)
        for w in sets:
            c = Weighted(t, w)
            cases += 1
            charges += len(w)
            avoided += c.copies == 0
            for _ in range(12):
                x = rng.randrange(c.n)
                q = rng.randrange(c.Q+1)
                y = c.history(x, q, c.h)
                if x+1 < c.n:
                    assert c.history(x+1, q, c.h) > y
                if q < c.Q:
                    assert c.history(x, q+1, c.h) > y
                sampled += 1
    print("larger loads, charged groups, zero copies, sampled cells",
          cases, charges, avoided, sampled)


if __name__ == "__main__":
    main()
