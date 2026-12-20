"""Exact rare-label, clipping, grid and fair-suffix controls."""
from fractions import Fraction as F
from itertools import product
from collections import Counter


def normalized(weights):
    return [F(x,sum(weights)) for x in weights]


def rows(p):
    return [p[:4],p[4:]]


def columns(p):
    return list(map(sum,zip(*rows(p))))


P = normalized([10**40,7,0,3,1,0,1,0])
Q = normalized([10**40,6,0,2,0,0,0,0])
mu,nu = columns(P),columns(Q)
tv = sum(abs(p-q) for p,q in zip(P,Q))/2
for label in product((0,1),repeat=4):
    for fallback in range(4):
        true,hybrid = [F(0)]*4,[F(0)]*4
        for p,q in zip(rows(P),rows(Q)):
            u = sum(x*y for x,y in zip(p,label))
            for w in range(4):
                true[w] += u*p[w]/sum(p)
                hybrid[w] += u*(q[w]/sum(q) if sum(q) else int(w==fallback))
        assert sum(abs(t-a) for t,a in zip(true,hybrid)) <= 4*tv
        pred = [min(1,x/b) if b else 0 for b,x in zip(nu,hybrid)]
        assert sum(abs(p*x-t) for p,x,t in zip(mu,pred,true)) <= 6*tv
print("null-prefix defaults and rare labels",64)

J=5
checked=0
for den in (7,10**40):
    for a in [F(x,den) for x in (0,1,den//2,den-1,den)]:
        for z in product((F(0),F(1,3),F(1)),repeat=J):
            p = sum(z)/J
            regret = sum((F(j,J)-a)*(x-int(a>F(j,J))) for j,x in enumerate(z,1))/J
            assert (p-a)**2 <= 2*regret + abs(p-a)/J
            checked += 1
print("fractional nonmonotone grid checks",checked)

# Three original positions, two fair suffix bits. Compare a literal
# conditional sibling on the enlarged law to paired access on the old law.
base = {x:p for x,p in zip(product((0,1),repeat=3),P) if p}
fair = list(product((0,1),repeat=2))
law = {x+b:p/4 for x,p in base.items() for b in fair}
for t in range(6):
    for original in law:
        direct = {z:v for z,v in law.items() if z[:t]==original[:t]}
        norm = sum(direct.values())
        direct = {z:v/norm for z,v in direct.items()}
        if t<3:
            pool = {x:p for x,p in base.items() if x[:t]==original[:t]}
            sim = {x+b:p/sum(pool.values())/4 for x,p in pool.items() for b in fair}
        else:
            sim = {original[:t]+b:F(1,2**(5-t)) for b in product((0,1),repeat=5-t)}
        assert direct==sim
for j in (1,2):
    tests=Counter()
    for x,p in law.items():
        old = int(x[1:3]==(1,0))
        y = int(2*x[-2]+x[-1] < 2*(1+old)-j)
        for z,q in law.items():
            if z[:1]==x[:1]:
                tests[z[1:3],z[3:],y] += p*q/sum(base[b] for b in base if b[:1]==x[:1])
    for w in product((0,1),repeat=2):
        assert len({tests[w,b,1] for b in fair})==1
print("extension comparisons",6*len(law),"plus transformed label checks")
