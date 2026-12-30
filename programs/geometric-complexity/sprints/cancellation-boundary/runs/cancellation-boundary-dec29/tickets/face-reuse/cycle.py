"""Finite face checks. Compare all first-order old coordinates and both signs."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "one-host"))
from dictionary import Face, binary_reading, switch, switch_score
from test_dictionary import config, dot


class Cycle:
    def __init__(self, n):
        self.n = n
        self.length = l = n-3
        self.r = r = n*l
        self.m = m = (r+3)//4*4
        self.s = 9*m//2

        def row(b, t):
            return m+3*(b-1)+t

        self.row = row
        self.links = []
        self.bound = []
        self.read = {}
        for b in range(1, r+1):
            nxt = b % r+1
            i = (b-1)//l
            self.links.append((b, 3, nxt, 2))
            if b % l:
                self.bound.append((nxt, 2))
            else:
                j = (i+1)%n
                self.read[tuple(sorted((i,j)))] = (nxt, 2, b)
        next_slot = [i*l+1 for i in range(n)]
        for i,j in combinations(range(n), 2):
            if (i,j) in self.read:
                continue
            b,c = next_slot[i], next_slot[j]
            next_slot[i] += 1
            next_slot[j] += 1
            self.links.append((b, 1, c, 1))
            self.bound.append((b, 1))
            self.read[i,j] = (c, 1, b)
        assert next_slot == [(i+1)*l+1 for i in range(n)]
        assert len(self.read) == n*(n-1)//2
        assert {row(b,t) for a,d,c,f in self.links for b,t in ((a,d),(c,f))} == \
            set(range(m+1,m+1+3*r))
        assert 2*len(self.links) == 3*r
        assert all(t <= 2 for b,t,c in self.read.values())

    def normal(self):
        u = Counter()
        for b,t,c,f in self.links:
            j,k = self.row(b,t), self.row(c,f)
            u['e', min(j,k), max(j,k)] += 2
            u['y', j,b] += 1
            u['y', k,c] += 1
        for j in range(self.m+3*self.r+1, self.m+self.s+1):
            u['y',j,1] += 1
        for b,t in self.bound:
            j = self.row(b,t)
            u['x',b] -= 1
            u['y',j,b] -= 1
            u['w',b,j] += 2
        for b in range(self.r+1,self.m+1):
            u['x',b] -= 1
        assert max(map(abs,u.values())) <= 2
        return u

    def old_point(self, word, leaves):
        x = dict(enumerate(word,1))
        x.update({b:0 for b in range(self.r+1,self.m+1)})
        y = {}
        for b,t,c,f in self.links:
            if t == 1:
                flag = x[b]
            elif b%self.length:
                flag = x[c]
            else:
                flag = leaves[b//self.length-1]
            y[b,t] = y[c,f] = flag
        return x,y

    def verify(self, x, y):
        # Negative sign flips the bit on a third port.
        flips = {b:x[b]^y[b,3] for b in range(1,self.r+1)}
        l = self.length
        inputs = tuple(x[i*l+1] for i in range(self.n))
        offset = {}
        for i in range(self.n):
            v = 0
            for b in range(i*l+1, (i+1)*l+1):
                offset[b] = v
                assert x[b] == (inputs[i]^v)
                v ^= flips[b]
        for (i,j),(b,t,c) in self.read.items():
            first = offset[b]
            second = offset[c] ^ (flips[c] if t == 2 else 0)
            reader = x[b]
            flag = y[b,t]
            assert (first^reader) == inputs[(b-1)//l]
            assert (second^flag) == inputs[(c-1)//l]
            ans = (first*second + (1-2*first)*second*reader +
                   first*(1-2*second)*flag + (1-2*first)*(1-2*second)*reader*flag)
            assert ans == inputs[i]*inputs[j]
        return tuple(flips.values()),inputs

    def full(self, x, y, flips, old, new, u):
        mate = {j:1 for j in old.J}
        for b,t,c,f in self.links:
            j,k = self.row(b,t),self.row(c,f)
            mate[j],mate[k] = (b,c) if y[b,t] else (k,j)
        full = binary_reading(new.h,config(new,x,mate))
        old_point = old.project(full)
        assert dot(u,old_point) == self.s
        assert old.expand(old.reduce(old_point)) == old_point
        a = {}
        for b,f in enumerate(flips,1):
            j = self.row(b,3)
            a['x',b] = a['y',j,b] = 2*f-1
            a['w',b,j] = 2-4*f
        a = new.expand_score(a)
        w = Counter(a)
        w.update(u)
        goal = self.s + sum(flips)
        assert dot(w,full) == goal
        factor,xor = switch_score(w,to_xor=True)
        assert dot(xor,switch(full,to_xor=True)) == factor*goal
        # Every reader is literally still present after deletion.
        for b,t,c in self.read.values():
            assert old_point[old.take['w',b,self.row(b,t)]] == x[b]*y[b,t]


def exhaustive(n):
    obj = Cycle(n)
    if n == 4:
        m = obj.m
        bits = range(1,m+1)
        old = Face(11*m//2,bits,{(b,obj.row(b,t)) for b in bits for t in (1,2)})
        new = Face(11*m//2,bits,{(b,obj.row(b,t)) for b in bits for t in (1,2,3)})
        u = old.expand_score(obj.normal())
    seen = set()
    for word in product((0,1),repeat=obj.r):
        for leaves in product((0,1),repeat=n):
            x,y = obj.old_point(word,leaves)
            label = obj.verify(x,y)
            assert label not in seen
            seen.add(label)
            if n == 4:
                obj.full(x,y,label[0],old,new,u)
    assert len(seen) == 2**(obj.r+n)
    print("inputs",n,"old vertices",len(seen),"signs",2**obj.r,"classes per sign",2**n)


if __name__ == "__main__":
    exhaustive(4)
    exhaustive(5)
    for n in (6,7,8,12,32):
        obj = Cycle(n)
        obj.normal()
        for j in range(32):
            word = [(i*i+11*i+7*j) % 23 < 9 for i in range(obj.r)]
            leaves = [(i+5*j) % 17 < 8 for i in range(n)]
            obj.verify(*obj.old_point(word,leaves))
        print("inputs",n,"active",obj.r,"padded",obj.m,"links",len(obj.links))
