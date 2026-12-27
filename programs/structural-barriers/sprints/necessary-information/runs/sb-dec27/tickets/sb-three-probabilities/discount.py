"""Exact checks for the averaged pair bounds."""
from fractions import Fraction as F
from itertools import product, combinations,combinations_with_replacement
from math import prod,comb
from pathlib import Path
from sys import path
path.insert(0,str(Path(__file__).resolve().parents[1]/'sb-erasure-mean'))
from counts import redraw, rank_law, span, mean, direct


def s(m,k):
    return rank_law(m,k)[k]


def law(n,k,p):
    a=[comb(n,m)*p**m*(1-p)**(n-m)*s(m,k) for m in range(n+1)]
    z=sum(a)
    w=[x/z for x in a]
    u=sum(m*t for m,t in enumerate(w))/n
    assert u<=(k+(n-k)*p)/n
    for d in range(1,n+1):
        assert sum(comb(m,d)*t for m,t in enumerate(w))<=comb(n,d)*u**d
    return z,w,u


def pair(a,b,k,i):
    return redraw(k,(a,b),i)/s(a,k)/s(b,k)-1


def spectrum():
    cnt=0
    for k in range(1,7):
        for a,b in combinations_with_replacement(range(k,10),2):
            ws=[F(0)]
            for i in range(1,a+1):
                v=pair(a,b,k,i)
                w=v-sum(comb(i,d)*y for d,y in enumerate(ws))
                assert w>=ws[-1]
                assert v/(2**i-1)<=pair(a,b,k,a)/(2**a-1)
                ws.append(w)
                cnt+=1
    print("rank covariance increments",cnt)
    # Direct character sums on the first h columns.
    for m,k in [(3,2),(4,3),(5,2)]:
        matrices=[vs for vs in product(range(1<<m),repeat=k) if span(vs)==k]
        for h in range(k+1):
            w=sum((-1)**sum((v>>i)&1 for i,v in enumerate(vs[:h])) for vs in matrices)
            assert F(w,len(matrices))==F((-1)**h,prod((1<<(m-l))-1 for l in range(h)))


def upper():
    cnt=0
    for k in range(1,5):
        for m in combinations_with_replacement(range(k,k+4),5):
            for j in range(min(m)+1):
                est=sum(pair(m[i],m[l],k,j)*prod(1/s(a,min(j,k)) for r,a in enumerate(m)
                         if r not in (i,l)) for i,l in combinations(range(len(m)),2))
                assert redraw(k,m,j)/prod(s(a,k) for a in m)-1<=est
                cnt+=1
    print("telescoping products",cnt)


def mixed(n,k,ps):
    data=[law(n,k,p) for p in ps]
    a=prod(t[0] for t in data)
    t,r=mean(n,k,ps)
    assert t==direct(n,k,ps)
    vals={p:mean(n,k,(p,p))[0]/law(n,k,p)[0]**2 for p in set(ps)}
    assert (t/a)**2*s(n,k)>=max(vals.values())**3
    assert t>=r
    print("normalized lower test",n,k,"real",t/a,"redraw",r/a,"largest pair",max(vals.values()))


def bigger():
    for n,k in [(24,6),(28,7),(48,9)]:
        p=(F(1,4),F(3,10),F(1,3))
        u=[law(n,k,q)[2] for q in p]
        assert max(u)<=F(1,2)
        # L=9 with three of each. Compare the k-th powers.
        assert (comb(9,2)*max(u)**7)**k*4**7<F(3,2)**k
        print("covered",n,k,"mean fractions",*[round(float(x),6) for x in u])


if __name__=="__main__":
    spectrum()
    upper()
    mixed(3,2,(F(2,7),)*3+(F(1,3),)*3+(F(4,5),)*3)
    bigger()
