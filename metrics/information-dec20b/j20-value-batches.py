"""Exact finite controls for the batch bounds. No external libraries."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def beta(n,d):
    m=n-1
    q=Q(1,2**d)
    cases=0
    for k in range(n):
        b=comb(m,k)*q**k*(1-q)**(m-k)
        for x in (Q(1,10),q,Q(2,5),Q(1)):
            integ=sum((-1)**j*comb(m-k,j)*x**(j+k+1)/(j+k+1)
                      for j in range(m-k+1))
            partial=n*integ/(q**k*(1-q)**(m-k))
            tail=sum(comb(n,j)*x**j*(1-x)**(n-j) for j in range(k+1,n+1))
            assert b*partial == tail
            cases+=1
    return cases


def trimmed():
    # The third cell can have high likelihood or be unsupported.
    cases=0
    for e in (Q(0), Q(1,128), Q(1,16)):
        ref = [(1-e)/2,(1-e)/2,e]
        laws = [[Q(i,16),Q(15-i,16),Q(1,16)] for i in (2,6,10,14)]
        keep = [[v/w if w and v<=3*w else Q(0) for v,w in zip(p,ref)] for p in laws]
        mass = [sum(v*w for v,w in zip(L,ref)) for L in keep]
        delta=1-min(mass)
        gamma=max(sum(abs(sum((v-w)*f for v,w,f in zip(p,ref,t))) for p in laws)/4
                  for t in product((-1,1),repeat=3))
        for h in range(1,6):
            cen=[]
            for i,j in product(range(4),repeat=2):
                x=sum(w*u*v for w,u,v in zip(ref,keep[i],keep[j]))
                assert x<=sum(w*v for w,v in zip(laws[i],keep[j]))
                z=x**h-mass[i]**h-mass[j]**h+1
                cen.append(z)
                cases+=1
            assert sum(cen)>=0
            assert sum(map(abs,cen))/16 <= 2*h*3**h*gamma+4*h*delta
    return cases


def matchings(indices):
    if not indices:
        yield ()
        return
    i=indices[0]
    for j in indices[1:]:
        for other in matchings(tuple(k for k in indices if k!=i and k!=j)):
            yield ((i,j),)+other


def toggles(n):
    original=tuple((2*i,2*i+1) for i in range(n))
    choices=list(matchings(tuple(range(2*n))))
    cases=0
    for other in choices:
        if other==original:
            continue
        moved=[pair for pair in other if pair not in original]
        pivots=[]
        seen=set()
        for a,b in moved:
            if not {a//2,b//2}&seen:
                pivots.append((a,b))
                seen.update((a//2,b//2))
        assert len(moved)<=4*len(pivots)
        buckets={}
        for x in product((0,1),repeat=2*n):
            active=[a for a,b in pivots if not x[a^1] and x[b]]
            k=sum(x[a]*x[b] for a,b in original)
            key=(k,tuple(-1 if j in active else v for j,v in enumerate(x)))
            value=sum(x[a]*x[b] for a,b in other)
            hit=buckets.setdefault(key,{})
            hit[value]=hit.get(value,0)+1
        for (_,key),hit in buckets.items():
            m=key.count(-1)
            start=min(hit)
            assert hit=={start+l:comb(m,l) for l in range(m+1)}
            cases+=1
    return cases


def drift(n,d):
    m=n-1
    q=Q(1,2**d)
    c=d/(2*(1-q))
    for k in range(n):
        t=Q(k,m)
        drift=(1-q)*t*c*(k-1-m*q)-q*(1-t)*c*(k-m*q)
        assert drift==c*(m*(t-q)**2-(1-q)*t)
    return n


if __name__=="__main__":
    print("partial beta",sum(beta(n,d) for n in range(2,16) for d in (2,3,4)))
    print("trimmed Gram",trimmed())
    print("pivot fibers",sum(toggles(n) for n in (2,3,4)))
    print("linear drift",sum(drift(n,d) for n in range(2,30) for d in (2,3,4)))
