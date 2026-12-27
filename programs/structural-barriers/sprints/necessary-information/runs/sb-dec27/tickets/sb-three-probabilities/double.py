"""Check the conditional pivot inequality and two-group powers by exact enumeration."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from sys import path

path.insert(0, str(Path(__file__).resolve().parents[1]/'sb-erasure-mean'))
from counts import span, rank_law, mean


def check(k, common, left, right):
    # All masks in I union Y, plus zero or one independent private row.
    n=len(common)+left+right
    masks=list(product(range(1<<n), range(2)))
    def score(rows,mask,private):
        missing=k-span(x for i,x in enumerate(rows) if mask>>i & 1)
        return rank_law(private,missing)[missing]
    outcomes=list(product(range(1<<k), repeat=left+right))
    g=[int(span(common+y[:left])==span(common+y[left:])==k) for y in outcomes]
    assert sum(g)
    assert F(sum(g), len(g))==prod(rank_law(i,k-span(common))[-1] for i in (left,right))
    mult=1<<k
    vals=[[int(mult*score(common+y,*m)) for y in outcomes] for m in masks]
    sums=[sum(v) for v in vals]
    conditional=[[x for x,hit in zip(v,g) if hit] for v in vals]
    total=0
    strict=0
    for u,s in zip(conditional,sums):
        for v in conditional:
            delta=len(g)*sum(x*y for x,y in zip(u,v))-s*sum(v)
            assert delta>=0
            total+=1
            strict+=delta>0
    # Two nonuniform mixtures, correlated positions within a mask.
    weights=[[1+(i*seed+i*i)%17 for i in range(len(masks))] for seed in (2,7)]
    h,j=[list(map(lambda col: sum(w*x for w,x in zip(ws,col)),zip(*vals))) for ws in weights]
    for s,t in product(range(5),repeat=2):
        assert len(g)**(s+t)*sum(z*x**s*y**t for x,y,z in zip(h,j,g))>=sum(g)*sum(h)**s*sum(j)**t
    print(k,common,left,right,total,strict)
    return total


if __name__=='__main__':
    print("total fixed pivots",sum(check(*args) for args in (
        (2,(),2,2), (2,(1,1),2,2), (3,(1,2,3),1,2), (4,(1,2,4),1,1))))
    a,b=mean(6,4,(F(1,3),)*2+(F(1,2),)*2+(F(3,4),)*2)
    assert a>b
    print("three probabilities, twice each, actual and redraw",a,b)
