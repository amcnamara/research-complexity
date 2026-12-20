"""Finite background checks. Exact rational sign scores and floating-point roots."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import exp, log
from random import Random


def example(m,r,seed):
    n = 2*m*r
    rng = Random(seed)
    # Entries are log(4097/4096) times these signs. Even after shifting
    # the diagonal, the spectral width is at most 2(n-1)/4096.
    assert 2*(n-1)*64 < 4096
    edges = [(i,j,rng.choice((-1,1))) for j in range(n) for i in range(j)]
    if seed == 0:
        edges = [(i,j,1 if j//r == i//r+m else 0) for i,j,_ in edges]
    if seed == 1:
        # Alternating matched rectangles plus no other interactions.
        edges = [(i,j,(-1)**(i//r) if j//r == i//r+m else 0) for i,j,_ in edges]
    counts = Counter()
    for x in product((-1,1),repeat=n):
        a = [sum(x[j:j+r]) for j in range(0,n,r)]
        t = sum(v*w for v,w in zip(a[:m],a[m:]))
        e = sum(c*x[i]*x[j] for i,j,c in edges)
        counts[t,e]+=1
    hist = Counter()
    for (t,e),k in counts.items():
        hist[t] += k * 4097**(len(edges)+e)*4096**(len(edges)-e)
    total = sum(hist.values())
    mu = Q(sum(t*w for t,w in hist.items()),r*total)
    var = Q(sum(t*t*w for t,w in hist.items()),r*r*total)-mu*mu
    assert abs(mu) <= Q(m,63) and Q(m,4) <= var <= 6*m
    if seed == 1 and m%2 == 0:
        assert mu == 0
    def at(u):
        weights = {t:(w/total)*exp(-u*t/r) for t,w in hist.items()}
        norm = sum(weights.values())
        first = sum(t*w for t,w in weights.items())/r/norm
        second = sum(t*t*w for t,w in weights.items())/(r*r)/norm
        assert m/4 <= second-first**2 <= 6*m
        return first
    l,h = -.125,.125
    assert at(l)>0>at(h)
    for _ in range(50):
        u = (l+h)/2
        if at(u)>0:
            l=u
        else:
            h=u
    assert m*abs(u)/4-1e-12 <= float(abs(mu)) <= 6*m*abs(u)+1e-12
    if seed==0:
        assert abs(u-r*log(4097/4096))<1e-12
    return abs(float(mu)),abs(u)


def price():
    cnt=0
    for w,b,a,c in product(range(1,9),range(0,65),range(0,65),range(1,9)):
        if abs(a-b)>4:
            continue
        x,y = (min(c,max(w,t/4)) for t in (a,b))
        assert x/2<=y<=2*x
        cnt+=1
    return cnt


if __name__ == '__main__':
    rows=[example(m,r,s) for m,r in [(2,2),(3,2),(2,3)] for s in range(12)]
    print("backgrounds",len(rows),"tilted variances",52*len(rows),
          "max drift and root",max(rows),"proxies",price())
