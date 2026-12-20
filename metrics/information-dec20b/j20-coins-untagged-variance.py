"""Finite conditional covariance tests with interactive leaves and pruning."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

n = 3
bits = list(product((0,1),repeat=n))
signs = list(product((-1,1),repeat=n))
words = list(product((-1,0,1),repeat=n))
δ = F(1,7)


def p(x,y):
    return F(1,2) if not y else F(2+x*y,8)


def record(x,y):
    # Bob, Alice, Bob. Include an input-selected score offset.
    t = (y[0]==0)
    s = x[1 if t else 0]
    f = (y[1]+s*y[2]>=0)
    v = tuple(((i+1)*s+(1 if f else -1))*(F(y[i])-F(x[i],2)*abs(y[i]))
              for i in range(n))
    return (t,s,f),v,sum(v)+s*x[2]


def all_records():
    for x,y in product(signs,words):
        leaf,v,w = record(x,y)
        # A genuinely joint deletion. It can zero individual observations.
        keep = F((sum(a*b for a,b in zip(x,y))+int(leaf[2]))%5,4)
        if not keep:
            continue
        mass = keep*prod(p(a,b) for a,b in zip(x,y))/len(signs)
        l = tuple(F(1,3)/p(a,b) for a,b in zip(x,y))
        for I in bits:
            flags = prod(δ*a if t else 1-δ*a for a,t in zip(l,I))
            yield x,leaf,y,I,l,v,w,mass*flags


def mean(rows,f):
    return sum(r[-1]*f(*r[:-1]) for r in rows)/sum(r[-1] for r in rows)


def covariance(rows,f,g):
    return mean(rows,lambda *x:f(*x)*g(*x))-mean(rows,f)*mean(rows,g)


def test():
    records=list(all_records())
    var,red={},{}
    checked=nonzero=0
    for R in bits:
        full=defaultdict(list)
        minus=defaultdict(list)
        for x,t,y,I,l,v,w,q in records:
            key=(x,t,tuple(z for z,r in zip(y,R) if r))
            full[key,I].append((w,y,q))
            for i in range(n):
                minus[key,i,I[:i]+I[i+1:]].append((w,l[i],v[i],I[i],q))
        var[R]=0
        red[R]=0
        for rows in full.values():
            center=mean(rows,lambda w,y:w)
            var[R]+=sum(q*(w-center)**2 for w,y,q in rows)
            for i in range(n):
                if R[i]:
                    continue
                for z in (-1,0,1):
                    cell=[r for r in rows if r[1][i]==z]
                    if cell:
                        red[R]+=sum(q for w,y,q in cell)*(mean(cell,lambda w,y:w)-center)**2
        for rows in minus.values():
            f0=[r for r in rows if not r[3]]
            f1=[r for r in rows if r[3]]
            W=lambda w,l,v,t:w
            V=lambda w,l,v,t:v
            L=lambda w,l,v,t:l
            m=mean(rows,L)
            c=covariance(rows,W,L)
            d=covariance(rows,V,L)
            r=mean(rows,V)
            before=covariance(rows,V,W)
            flagged=m*covariance(f1,lambda w,l,v,t:v/l,W)
            average=δ*m*covariance(f1,V,W)+(1-δ*m)*covariance(f0,V,W)
            assert flagged==before-r*c/m
            assert covariance(f0,lambda w,l,v,t:l/(1-δ*l),W)==c/(1-δ*m)**2
            assert average==before-δ*c*d/(m*(1-δ*m))
            assert flagged-average==c*(δ*d-r*(1-δ*m))/(m*(1-δ*m))
            checked+=1
            nonzero+=flagged!=average
    for t in (F(1,10),F(1,3),F(2,3),F(19,20)):
        deriv=weighted=0
        for R in bits:
            k=sum(R)
            u=t**k*(1-t)**(n-k)
            deriv+=u*(F(k)/t-(n-k)/(1-t))*var[R]
            weighted+=u*red[R]
        assert weighted==-(1-t)*deriv
    assert nonzero>0
    print('retained records, deletion cells, nonzero corrections',len(records),checked,nonzero)
    print('exact derivative densities',4)


if __name__=='__main__':
    test()
