"""Finite density trees and the distinction between marginal and joint atoms."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import log


def subsets(s):
    for k in range(1,len(s)+1):
        yield from combinations(s,k)


def restrict(x,s):
    return tuple(x[i] for i in s)


def entropy(p):
    return -sum(float(q)*log(float(q)) for q in p if q)


def dist(w):
    n=sum(w.values())
    return {u:F(v,n) for u,v in w.items() if v}


def atoms(p,s):
    a=Counter()
    for x,q in p.items():
        a[restrict(x,s)] += q
    return a


def branch(p,s,y):
    return [dist({x:q for x,q in p.items() if (restrict(x,s)==y)==flag})
            for flag in (True,False)]


def tree(p,live,report):
    if not p:
        return 0,0.,0.,0
    for s in subsets(live):
        for y,w in atoms(p,s).items():
            if report:
                bound=F(1,3)**len(s)
            else:
                bound=F(4,5)**sum(v==0 for v in y)*F(4,15)**sum(v!=0 for v in y)
            if w<=bound:
                continue
            left,right=branch(p,s,y)
            a,b,c,d=tree(left,tuple(i for i in live if i not in s),report)
            e,f,g,h=tree(right,live,report)
            t=float(w)
            return (a+e,entropy([w,1-w])+t*b+(1-t)*f,
                    t*(len(s)+c)+(1-t)*g,d+h+(len(s)>1))
    # A full simultaneous terminal check, including all non-singleton sets.
    for s in subsets(live):
        for y,w in atoms(p,s).items():
            bound=F(1,3)**len(s) if report else F(4,5)**y.count(0)*F(4,15)**(len(s)-y.count(0))
            assert w<=bound
    return 1,0.,0.,0


def divergence(p):
    return sum(float(q)*log(float(q)/(0.2**x.count(0)*(1/15)**(len(x)-x.count(0))))
               for x,q in p.items())


def stress():
    # The first alphabet has four possible reports per block. On the
    # input side the 13 letters have reference probabilities 1/5 and 1/15.
    hits=[0,0]
    leaves=[0,0]
    for i in range(12):
        for j in (0,1):
            if j:
                p=dist({x:1+(x[0]==x[1])*(i+7) for x in product(range(4),repeat=3)})
            else:
                p=dist({x:1+(x[0]==x[1])*(20*i+5)
                        for x in product(range(13),repeat=2)})
            n=len(next(iter(p)))
            count,h,cost,multi=tree(p,tuple(range(n)),j)
            if j:
                assert h<=(1+log(3))*cost+1e-10
            else:
                assert (log(4)-1)*cost<=divergence(p)+1e-10
            hits[j]+=multi
            leaves[j]+=count
    assert min(hits)>0
    print("input and report leaves",leaves,"joint splits",hits)


def exceptional():
    # Contrast mass after retaining an exceptional residue with just
    # the unmarked bias, and with total tested Fourier mass.
    checks=0
    for f in range(1,128):
        p=dist({(i,j):1+((f>>(i+2*j))&1)*(1+i+j) for i,j in product(range(2),repeat=2)})
        d=[p[0,j]-p[1,j] for j in range(2)]
        tv=sum(abs(v) for v in d)/2
        flat=sum(abs(p[i,j]-(p[0,j]+p[1,j])/2) for i,j in p)/2
        assert tv==flat and abs(sum(d))/2<=tv
        checks+=1
    print("joint exceptional comparisons",checks)


if __name__=="__main__":
    stress()
    exceptional()
