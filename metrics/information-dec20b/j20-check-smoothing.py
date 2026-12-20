"""Exact enclosures of conditional prefix affinity costs, and lattice alias controls."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod


def sqrt_bounds(q):
    t = 10**16
    m = isqrt((q.numerator*t*t)//q.denominator)
    return F(m,t),F(m+1,t)


def test(base,event):
    masses = {x:prod(row[y] for row,y in zip(base,x))
              for x in product(range(3), repeat=len(base)) if event(x)}
    p = sum(masses.values())
    assert p>0
    prefixes = {}
    for x,b in masses.items():
        for i in range(len(base)+1):
            z = x[:i]
            prefixes[z] = prefixes.get(z,F(0))+b
    intervals = {}
    for z,parent in prefixes.items():
        if len(z)==len(base):
            continue
        pairs = [sqrt_bounds(u*prefixes.get(z+(j,),F(0))/parent)
                 for j,u in enumerate(base[len(z)])]
        intervals[z] = tuple(map(sum,zip(*pairs)))
    lo,hi = [sum(b/prod(intervals[x[:i]][j] for i in range(len(x)))
                  for x,b in masses.items())/p for j in (1,0)]
    assert lo**2 <= 1/p <= hi**2
    assert hi-lo < F(1,10**11)
    return len(masses),len(intervals)


base = [tuple(F(u,7) for u in row) for row in ((1,2,4),(3,2,2),(2,1,4))]*2
tests = [lambda x:True,lambda x:x[1]==x[0] and x[4]==x[5],
         lambda x:x[0]!=2 or x[1:]==(0,)*5,
         lambda x:x[:3]==x[3:],
         lambda x:sum(x)%3==x[0],
         lambda x:x==(2,)*6]
for i in range(7):
    tests.append(lambda x,i=i:x.count(1)==i)
print("supported paths, prefix nodes",tuple(map(sum,zip(*(test(base,e) for e in tests)))))

# For each fixed-margin table, the retained cells are free integer coordinates.
# A nonzero residue matrix modulo m changes phase on some 2-by-2 move,
# even when the two underlying letters are unevenly distributed.
tested = 0
for m in (2,3,4,5,6):
    for t in product(range(m),repeat=4):
        if not any(t):
            continue
        x,y = divmod(next(j for j,u in enumerate(t) if u),2)
        matrix = [list(t[:2])+[0],list(t[2:])+[0],[0]*3]
        move = [[(int(i==x)-int(i==2))*(int(j==y)-int(j==2))
                 for j in range(3)] for i in range(3)]
        assert all(sum(r)==0 for r in move) and all(sum(c)==0 for c in zip(*move))
        assert sum(a*b for r,s in zip(matrix,move) for a,b in zip(r,s))%m
        tested += 1
print("nonzero frequencies with detected lattice move",tested)
