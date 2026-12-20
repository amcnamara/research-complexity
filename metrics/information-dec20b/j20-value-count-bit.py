"""Exact checks for the four statistics. Small examples use direct tilts."""
from fractions import Fraction as F
from itertools import product
from math import comb


def count(x,d):
    return sum(all(x[i:i+d]) for i in range(0,len(x),d))


def hists(n,d):
    m = n-1
    # H_k starts with one full block, a binomial d-2, then m-1 nonfull.
    hist = {d+j:F(comb(d-2,j),2**(d-2)) for j in range(d-1)}
    out = []
    for k in range(m-1,-1,-1):
        out.append({s+k*d:p for s,p in hist.items()})
        new = {}
        for s,p in hist.items():
            for j in range(d):
                new[s+j]=new.get(s+j,F())+p*F(comb(d,j),2**d-1)
        hist = new
    return out[::-1]


def drift(f,k,q):
    m=len(f)
    t=F(k,m)
    return (1-q)*t*f[max(0,k-1)]-q*(1-t)*f[min(m-1,k)]


def single_levels(n,d):
    m=n-1
    q=F(1,2**d)
    out = hists(n,d)
    alpha = F(n*d,2)
    for f in (lambda h: F(1),lambda h:F(h),lambda h:F(2)**min(0,h-alpha),
              lambda h:F(2)**min(0,alpha-h)):
        z=[sum(p*f(h) for h,p in r.items()) for r in out]
        direct = [0]*(n+1)
        sizes = [0]*(n+1)
        for x in product(range(2),repeat=n*d):
            k=count(x,d)
            sizes[k]+=1
            direct[k]+=(1-x[0])*(x[d]-x[1])*f(sum(x))
        assert not direct[n]
        for k in range(n):
            theory = F(n-k,n)*drift(z,k,q)/(4*(1-q)**2)
            assert direct[k]/sizes[k]==theory
    return 4*(n+1)


def tails(n,d):
    q=F(1,2**d)
    m=n-1
    data=hists(n,d)
    floor=F(1,2**(2*n*d))
    s=0
    for sign in (1,-1):
        def test(h):
            return floor+F(2)**min(0,sign*(h-(n*d)//2)-((n*d)//2-2))
        curve=[sum(p*test(h) for h,p in a.items()) for a in data]
        for k in range(n):
            if sign*(k-q*m)<=1:
                assert sign*drift(curve,k,q)<=-floor/m
                s+=1
    return s


def covariance():
    trials=0
    m=6
    q=F(1,4)
    for v in product(range(3), repeat=m+1):
        if not sum(v):
            continue
        p=[F(t,sum(v)) for t in v]
        for g in ([int(k>=3) for k in range(m+1)], [F(k,m) for k in range(m+1)]):
            u=sum(a*(F(k,m)-q) for k,a in enumerate(p))
            z=sum(a*g[k]*(F(k,m)-q) for k,a in enumerate(p))
            cov=z-u*sum(a*b for a,b in zip(p,g))
            assert cov>=sum(p[:1])*sum(p[3:])*F(3,m)*(g[3]-g[0])
            trials+=1
    return trials


if __name__=="__main__":
    print("level/drift", sum(single_levels(n,d) for n,d in [(3,2),(4,2),(4,3),(3,4)]))
    print("tilted tails", tails(32,2)+tails(64,3))
    print("covariance",covariance())
