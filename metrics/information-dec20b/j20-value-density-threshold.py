"""Rational rectangle certificate and selected-cell posterior checks."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import Counter


def p(u,v):
    return (1-v)/(u-v)


def inv_odds_at_most(l,q,r):
    # exp(-D(l||q)) <= r via positive integer powers.
    assert 0<q<l<1 and r>0
    i,d=l.numerator,l.denominator
    return (q/l)**i*((1-q)/(1-l))**(d-i) <= r**d


def certify():
    counts=Counter()
    def visit(u,v,h,d):
        # [u,u+h] times [v-h,v] inside [1,2] times [0,1].
        if min(u+h-1,1-v+h)<=F(1,8):
            counts["edge",d]+=1
            return
        top=u*p(u,v-h)-F(1,8)
        if top<=0:
            counts["mass",d]+=1
            return
        bottom=p(u+h,v)
        r=bottom*(1-top)/(top*(1-bottom))
        if v < u and r > 0 and inv_odds_at_most(u/2,v/2,r):
            counts["KL",d]+=1
            return
        assert d<15
        for a,b in product((0,h/2),repeat=2):
            visit(u+a,v-b,h/2,d+1)
    visit(F(1),F(1),F(1),0)
    assert sum(n*F(1,4)**d for (_,d),n in counts.items())==1
    print("rectangles and depth",sum(counts.values()),max(d for _,d in counts))
    # The opposite strict certificate at [0,21/10].
    # p=1/2. It suffices to have exp(-D)>3/5+1/1000.
    r=F(601,1000)
    assert not inv_odds_at_most(F(5,7),F(5,21),r)
    assert F(3,4)-1/(1+r)>F(1,8)+F(1,10000)


def powers():
    count=0
    for lev in (F(1,5),F(1,10),F(1,100)):
        for slopes in product((F(0),lev/5,lev/2,lev),repeat=4):
            weights=[F(1)]
            for c in slopes:
                u=c/lev
                weights=[(1-u)*a+u*b for a,b in
                         zip(weights+[F(0)],[F(0)]+weights)]
            assert min(weights)>=0 and sum(weights)==1
            for t in (F(0),F(1,2),F(3,2),F(21,10)):
                assert prod(1+c*t for c in slopes)==sum(
                    a*(1+lev*t)**j for j,a in enumerate(weights))
            count+=1
    print("likelihood products",count)


if __name__=="__main__":
    certify()
    powers()
