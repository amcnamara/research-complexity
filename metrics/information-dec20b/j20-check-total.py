"""Rare revisits, signed third moments and a one-bit fit comparison."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def rare():
    # Four rare markers, a filler and an outside atom.
    for k in (7, 65, 1024):
        e = F(1, 2**k)
        q = [e*e]*4+[e-4*e*e, 1-e]
        p = [[F(i==j, 4) for j in range(4)]+[F(0), F(3,4)] for i in range(4)]
        a2 = F(1,32)/(e*e)+F(9,16)/(1-e)
        for i,j in combinations(range(4), 2):
            assert sum((x+y)**2/(4*z) for x,y,z in zip(p[i],p[j],q)) == a2
        def mass(row, event):
            return sum((row[i] for i in event), F(0))
        def exc(row, event):
            return mass(row,event)**2 > a2*mass(q,event)
        whole = set(range(6))
        window = set(range(5))
        for mask in range(64):
            event = {j for j in whole if (mask>>j)&1}
            assert sum(exc(row,event) for row in p) <= 1
        assert mass(q,{0})/mass(q,window) == e
        assert mass(p[0],{0}) == mass(p[0],window) == F(1,4)
        exits = [F(0)]*4
        clean = [F(0)]*4
        visits = 0
        def walk(ev, good, t, bits):
            nonlocal visits
            visits += 1
            def reach(i, state):
                return prod(mass(p[i],u) for u in state)
            if t == 4:
                for i in good:
                    clean[i] += reach(i,ev)
                return
            speaker = t % 2
            query = window if t < 2 else {int(bits[0])*2 + int(bits[1])}
            for ans in (False, True):
                child = ev.copy()
                child[speaker] = ev[speaker] & (query if ans else whole-query)
                lost = {i for i in good if exc(p[i], child[speaker])}
                assert len(lost) <= 1
                for i in lost:
                    assert reach(i,child) <= reach(i,ev)
                    assert reach(i,ev)**2 <= a2**t * prod(mass(q,u) for u in ev)
                    exits[i] += reach(i,child)
                walk(child, good-lost, t+1, bits+[ans])
        walk([whole,whole],set(range(4)),0,[])
        assert all(x+y == 1 for x,y in zip(exits,clean))
        assert sum(exits) and sum(clean)
        print("k", k, "prefixes", visits, "exit masses", exits)


def moment():
    tests = 0
    for sign in (-1,1):
        rows = [(1+x,1+y,1+sign*x*y) for x,y in product((-1,1),repeat=2)]
        def c(idx):
            return F(sum(prod(row[i] for i in idx) for row in rows), 4)
        assert c((0,1,2)) == 1+sign and c((1,1,1)) == 4
        assert all(c(ij)==1 for ij in combinations(range(3),2))
        for t in range(2,6):
            for idx in product(range(3), repeat=t):
                for d in (F(1,16),F(1,2)):
                    b = sum(c(idx[:j+1])>c(idx[:j])+d for j in range(t))
                    assert c(idx) <= (1+d)**(t-b) * 2**b
                    tests += 1
    print(tests, "paths including vanished products")


def one_bit():
    tests = 0
    for m in range(1,513):
        for common in range(m+1):
            tv = F(m-common,m)
            first_exclusive = F(2*(m-common),2*m-common)
            assert tv/2 <= first_exclusive/2 == tv/(1+tv) <= tv
            tests += 1
    print(tests, "one-bit fit comparisons")


if __name__ == "__main__":
    rare()
    moment()
    one_bit()
