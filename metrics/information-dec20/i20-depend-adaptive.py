"""Exact conditional selection checks on positive and singular binary laws."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

sites = frozenset(range(6))
pairs = tuple(combinations(sorted(sites),2))
states = tuple(product((0,1),repeat=6))
masks = [frozenset(i for i in sites if x[i]) for x in states]
eta = F(1,512)


def shift(x,leak):
    # Selector in the first two letters. Pairs are permuted by x[0].
    a = 8-leak if x[0]==x[1] else leak
    return a*prod(1+(x[2+i]==x[4+(i^x[0])]) for i in (0,1))


def fixed(x):
    return prod(1+(x[i]==x[i+1]) for i in (0,2,4))


def hidden(x):
    return sum(prod(5 if y==h else 1 for y in x) for h in (0,1))


def global_parity(x):
    return 1+(sum(x)%2==0)


def groups(words,indices):
    result = defaultdict(list)
    for x in words:
        result[tuple(x[i] for i in sorted(indices))].append(x)
    return result.values()


def valid(q):
    a,b,c,d = q
    return min(q)>=F(1,8) and max(a*d,b*c)>=4*min(a*d,b*c)


def tv(p,q):
    return sum(abs(a-b) for a,b in zip(p,q))/2


def check(weights):
    w = {x:weights(x) for x in states if weights(x)}

    def mass(cell):
        return sum(w[x] for x in cell)

    def row(cell,B):
        counts=[0]*4
        for x in cell:
            counts[2*x[B[0]]+x[B[1]]]+=w[x]
        return tuple(F(k,mass(cell)) for k in counts)

    full={}
    for B in pairs:
        for cell in groups(w,sites.difference(B)):
            q=row(cell,B)
            for x in cell:
                full[x,B]=q

    drift=defaultdict(F)
    hits=defaultdict(int)
    tested=chosen=thinned=0
    for free in masks:
        for cell in groups(w,sites-free):
            active=[]
            for B in pairs:
                if not free.issuperset(B):
                    continue
                tested+=1
                avg=row(cell,B)
                refs=set(full[x,B] for x in cell)
                errors={q:sum(w[x]*tv(q,full[x,B]) for x in cell)/mass(cell)
                        for q in refs}
                for x in cell:
                    drift[x,B]+=errors[full[x,B]]/16
                eligible=[v for v in refs if valid(v) and errors[v]<=eta]
                if not eligible:
                    continue
                q=eligible[0]
                assert tv(avg,q)<=eta
                assert sum(w[x]*tv(avg,full[x,B]) for x in cell)<=2*eta*mass(cell)
                assert all(set(B).isdisjoint(C) for C in active)
                active.append(B)
                chosen+=1
                for x in cell:
                    hits[x,B]+=1
                for pins in masks:
                    if not pins<=free.difference(B):
                        continue
                    cost = sum(mass(h)*tv(q,row(h,B)) for h in groups(cell,pins))
                    assert cost <= eta*mass(cell)
                    thinned+=1
    qualified=0
    for x in w:
        deg=defaultdict(int)
        for B in pairs:
            if valid(full[x,B]) and drift[x,B]<=eta/2:
                assert hits[x,B]>=8  # 16 possible masks conditional on B free
                qualified+=1
                for i in B:
                    deg[i]+=1
        assert max(deg.values(),default=0)<=8
    return tested,chosen,thinned,qualified


if __name__=='__main__':
    assert check(global_parity)[-1]==0
    # All unconditional pair marginals of the hidden-star mixture agree.
    assert valid(tuple(F(a,72) for a in [26,10,10,26]))
    assert check(fixed)[-1]==192
    for name,law in (("fixed",fixed),("noisy",lambda x:shift(x,1)),("exact",lambda x:shift(x,0)),
                     ("hidden",hidden),("parity",global_parity)):
        print(name,check(law))
