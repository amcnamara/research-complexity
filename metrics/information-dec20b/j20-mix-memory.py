"""Exact product weights, marginal repair, and local score controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod,comb


def rows(k,l,r):
    rows=Counter()
    for t in product(range(r+1),repeat=k+2*l):
        counts=prod(comb(r,a) for a in t)
        v=[2*a-r for a in t]
        score=sum(x*y for x,y in zip(v[k::2],v[k+1::2]))
        rows[tuple(v[:k]),score]+=counts
    return rows


def dot(a,b):
    return sum(i*j for i,j in zip(a,b))


def encode(a,p):
    # Rounding to multiples of 3 with assigned integer weights over 3^k.
    # Deliberately coarse to exercise contamination and absent rows.
    options=[(x//3*3,x//3*3+3) for x in a]
    out=Counter()
    for b in product(*options):
        weight=prod(3-abs(x-y) for x,y in zip(a,b))
        if weight:
            out[b,2*(p//2)]+=weight
    assert sum(out.values())==3**len(a)
    for i in range(len(a)):
        assert sum(x[i]*v for (x,t),v in out.items())==3**len(a)*a[i]
    return out


def check(k,l,h,r,w):
    left,right=rows(k,l,r),rows(k,h,r)
    p,q=Counter(),Counter()
    pr,qr=Counter(),Counter()
    cols={}
    for x,n in left.items():
        a,t=x
        enc=encode(a,t)
        for y,m in right.items():
            b,u=y
            p[x,y]=n*m*(abs(t+u+dot(a,b))<=w)
            q[x,y]=n*m*sum(v for (z,t0),v in enc.items() if abs(t0+u+dot(z,b))<=w)
            pr[x]+=p[x,y]
            qr[x]+=q[x,y]
        for z,t0 in enc:
            if (z,t0) not in cols:
                cols[z,t0]={y:m for y,m in right.items() if abs(t0+y[1]+dot(z,y[0]))<=w}
    normp,normq=sum(p.values()),sum(q.values())
    assert normp>0 and normq>0
    masses={j:sum(c.values()) for j,c in cols.items()}
    default=next(j for j,v in masses.items() if v)
    sent=Counter()
    hit=Counter()
    cost=raw=repair=0
    for x in left:
        enc=encode(*x)
        posterior={j:F(n*masses[j]*left[x],qr[x]) for j,n in enc.items()
                   if masses[j]} if qr[x] else {default:F(1)}
        assert sum(posterior.values())==1
        for y in right:
            goal=F(p[x,y],normp)
            coarse=F(q[x,y],normq)
            law=F(0)
            for j,t in posterior.items():
                z=t*cols[j].get(y,0)/masses[j]
                law+=z
                sent[j]+=pr[x]*z
                if k==0 and abs(x[1]+y[1])<=w:
                    hit[j]+=pr[x]*z
            assert not qr[x] or law==F(q[x,y],qr[x])
            last=F(pr[x],normp)*law
            cost+=abs(last-goal)
            raw+=abs(coarse-goal)
            repair+=abs(last-coarse)
    assert sum(sent.values())==normp
    assert repair==sum(abs(F(pr[x],normp)-F(qr[x],normq)) for x in left)
    assert cost<=2*raw
    if k==0:
        cap=max(sum(pr[x] for x in left if abs(x[1]+y[1])<=w) for y in right)
        assert all(hit[j]<=cap for j in sent)
        assert sum(hit.values())>=normp*(1-cost/2)
    return len(p),sum(pr[x]>0 and not qr[x] for x in left),cost>0


if __name__=="__main__":
    out=[]
    for m,r in [(2,3),(3,2),(4,2),(4,1)]:
        for k in range(m+1):
            for l in range(m-k+1):
                for w in [1,2,3]:
                    out.append(check(k,l,m-k-l,r,w))
    print("instances",len(out),"cells, missing, nonzero loss",list(map(sum,zip(*out))))
