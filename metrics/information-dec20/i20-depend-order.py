"""Rational base-two version of the two-component comparison."""
from fractions import Fraction as F
from itertools import product
from math import comb,prod


def check(d,m,r):
    sizes=[m+int(j<r) for j in range(d)]
    center=[j//2 for j in sizes]
    L=m**(d-2)
    def scores(t):
        s=sum(j*(j-1) for j in t)
        z=sum((j-1)**2 for j in t)
        return -10*L*s+prod(t),-8*L*s,-8*L*z
    states=[]
    matches=F()
    Z=Z0=Z1=0
    for x in product(*(range(j+1) for j in sizes)):
        t=tuple(i-j for i,j in zip(x,center))
        mass=prod(comb(j,i) for i,j in zip(x,sizes))
        u,v,w=[F(2)**n for n in scores(t)]
        assert u<=v+w<=u+F(2)**(1-8*L)
        if all(0<=i<=1 for i in t):
            matches+=mass*u*prod(F(i if a else j-i,j) for a,i,j in zip(t,x,sizes))
        states.append((mass,u,v+w))
        Z+=mass*u
        Z0+=mass*v
        Z1+=mass*w
    eps=F(2)**(1-8*L)*(m+2)**d
    assert Z0>0 and Z1>0 and Z<=Z0+Z1<=Z*(1+eps)
    assert matches/Z >= (1-eps)/2**d
    tv=sum(mass*abs(u/Z-v/(Z0+Z1)) for mass,u,v in states)/2
    assert tv<=eps
    count=0
    for x in product(*(range(j) for j in sizes)):
        alt=0
        for b in product(range(2),repeat=d):
            t=[i-j+a for i,j,a in zip(x,center,b)]
            u,_,_=scores(t)
            if list(x)==center:
                assert u==prod(b)
            alt+=(-1)**sum(b)*u
        assert alt==(-1)**d
        count+=1
    return len(states),count,float(tv)


if __name__=='__main__':
    for d,m,r in [(3,2,0),(3,3,2),(3,4,1),(3,6,0),(4,2,2),(4,3,0),(5,2,1)]:
        print(d,m,r,*check(d,m,r))
