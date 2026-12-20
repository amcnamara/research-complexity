"""Exact thinning and smoothing tests, floating sign-phase checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, cos, pi, sin, sqrt
from cmath import exp


def binomial(n,p):
    return [comb(n,j)*p**j*(1-p)**(n-j) for j in range(n+1)]


def walk(q):
    a,b=(1-q)**2,q*q
    cur={0:F(1)}
    mix=defaultdict(F)
    cases=0
    for s in range(1,81):
        nxt=defaultdict(F)
        for i,w in cur.items():
            mix[i]+=w
            nxt[i-1]+=w*b
            nxt[i]+=w*(1-a-b)
            nxt[i+1]+=w*a
        norm=sum(abs(mix[i]-mix[i-1]) for i in range(-s,s+1))
        shift=sum(abs(nxt[i]-int(i==0)) for i in range(-s,s+1))
        assert (a-b)*norm<=shift<=2 and sum(mix.values())==s
        cur=nxt
        cases+=1
    return cases


def recurrence(p,q):
    r=p/(1-p)
    # Two fixed input groups of length 4. k,l revealed. i,j positive.
    # Project a bounded all-revealed profile to each mask.
    def value(k,l,i,j):
        s=F(0)
        for a,u in enumerate(binomial(4-k,1-q)):
            for b,v in enumerate(binomial(4-l,q)):
                s+=u*v*F((5*(a+i)+7*(j+b)**2+1)%13-6,12)
        return s*r**(8-k-l)*min(1,r**(-8))
    H={(k,l,i,j):value(k,l,i,j) for k,l in product(range(5),repeat=2)
       for i,j in product(range(k+1),range(l+1))}
    assert max(map(abs,H.values()))<=F(1,2)
    cells=0
    for (k,l,i,j),old in H.items():
        for t in range(1,min(4-k,4-l)+1):
            plus=binomial(t,1-q)
            minus=binomial(t,q)
            a=[H[k+t,l,i+u,j] for u in range(t+1)]
            b=[H[k,l+t,i,j+v] for v in range(t+1)]
            for weights,high in ((plus,a),(minus,b)):
                mean=sum(w*f for w,f in zip(weights,high))
                rms=sum(w*(f-old)**2 for w,f in zip(weights,high))
                assert mean==old/r**t
                assert rms==sum(w*f*f for w,f in zip(weights,high))+(1-2/r**t)*old*old
            for u,v in product(range(t+1),repeat=2):
                assert (k+t+l,i+u+j)==(k+l+t,i+u-v+j+v)
                cells+=1
    return cells


def phases(q):
    cases=0
    for n in (12,40,117,611):
        for delta in (.04,1/n,n**(-.62)):
            p=.5+delta
            r=1-2*q
            s=sqrt((1-((1-p)/p)**2)/(1-r*r))
            if s>1:
                continue
            c=sqrt(1-s*s)
            for x in (-1,1):
                w={y:(c+1j*s*y)*((1-p)/p)/(c+1j*r*s*x) for y in (-1,1)}
                assert max(abs(abs(v)-1) for v in w.values())<1e-12
                assert abs(p*((1-q)*w[x]+q*w[-x])-(1-p))<1e-12
                cases+=1
    return cases


def rectangle(n):
    # Fixed interactive transcript plus a complex test on the actual count.
    words=list(product((-1,1),repeat=n))
    cases=0
    for j in range(1,18):
        angle=j*pi/68
        leaves=defaultdict(complex)
        for x,y in product(words,repeat=2):
            a=int(sum(x)>0)
            b=int(sum(y[a:])>0)
            c=x[(a+2*b)%n]
            t=(a,b,c)
            leaves[t]+=exp(1j*angle*sum(u*v for u,v in zip(x,y)))/4**n
        assert sum(map(abs,leaves.values()))<=cos(angle)**n*len(leaves)**(sin(angle)**2)+1e-12
        cases+=len(leaves)
    return cases


if __name__=='__main__':
    print('exact walk times',sum(walk(q) for q in (F(1,31),F(1,4),F(49,100))))
    print('exact thinning paths',sum(recurrence(p,q) for p in (F(7,16),F(1,2),F(9,16))
                                     for q in (F(1,5),F(3,8))))
    print('floating phase rows',sum(phases(q) for q in (.1,.25,.4)))
    print('floating leaves',sum(rectangle(n) for n in range(3,8)))
