"""Exact tests of small hidden boxes and affine height rescaling."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def balance(f, arcs, m):
    return all(sum(x*((i==v)-(j==v)) for (i,j),x in zip(arcs,f))==0 for v in range(m))


def check(m):
    arcs = list(permutations(range(m),2))
    assert arcs[0]==(0,1)
    vertices = [f for f in product((0,1),repeat=len(arcs)) if balance(f,arcs,m)]
    differences = set()
    for x in vertices:
        if x[0]:
            continue
        for y in vertices:
            if not y[0]:
                continue
            # The minimal face fixes all common box coordinates.
            free = [z for z in vertices if all(a!=b or c==a for a,b,c in zip(x,y,z))]
            if len(free)!=2:
                continue
            v = tuple(b-a for a,b in zip(x,y))
            differences.add(v)
            degrees = [sum(a!=0 and i in e for a,e in zip(v,arcs)) for i in range(m)]
            assert all(d in (0,2) for d in degrees)
            assert sum(v)<=sum(map(abs,v))<=m
            for lo,hi in ((F(0),F(1)),(F(1,4),F(2,5)),(F(1,3),F(2,3))):
                for a,d in zip(x,v):
                    assert ((a+hi*d)-(a+lo*d))/(2*(hi-lo))==F(d,2)
    tight = {v for v in differences if sum(v)==m}
    assert len(tight)==factorial(m-2)
    assert all(all(a>=0 for a in v) for v in tight)
    assert tuple(int(set(e)=={0,1}) for e in arcs) in differences
    return len(vertices),len(differences),len(tight)


if __name__=="__main__":
    for m in (3,4):
        print(m,check(m))
