"""Exact exposed-face and preimage tests for the boundary transfer."""
from itertools import combinations, product
from fractions import Fraction as F


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def times(t, v):
    return tuple(t*a for a in v)


def point(x):
    return x+tuple(a*b for a, b in combinations(x, 2))


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def frustum(d):
    words = list(product((0, 1), repeat=d))
    # K plus one horizontal copy of the correlation body
    v = {(h,x): (h,)+times(1+h, point(x)) for x in words for h in (0,1)}
    zeros = (0,)*(d*(d-1)//2)
    chords = 0
    for x in words:
        # The whole pair is exposed with a unique tail optimizer.
        z = (-sum(x),)+tuple(2*i-1 for i in x)+zeros
        assert {i for i,p in v.items() if dot(z,p)==sum(x)} == {(0,x),(1,x)}
        assert all(dot(z,p)<=sum(x) for p in v.values())
        assert add(v[1,x],times(-1,v[0,x]))==(1,)+point(x)
        for y in words:
            if x==y:
                continue
            # The off-diagonal chord midpoint is a positive combination
            # of all four vertices on the two labels.
            mid = times(F(1,2),add(v[0,x],v[1,y]))
            mix = add(times(F(1,6),add(v[0,x],v[1,x])),
                      times(F(1,3),add(v[0,y],v[1,y])))
            assert mix==mid
            chords += 1
    ties = 0
    for signs in product((-1,0,1),repeat=d):
        best=signs.count(1)
        z=(-best,)+signs+zeros
        active={x for x in words if dot(z,(1,)+point(x))==0}
        winners={k for k,p in v.items() if dot(z,p)==best}
        assert winners==set(product((0,1),active))
        assert len(active)==2**signs.count(0)
        ties += 1
    return len(words),chords,ties


def transverse():
    # At a unique active label a horizontal segment in a pair
    # coordinate is still free. Four points tie at the wall.
    for x in product((0,1),repeat=3):
        z=(-sum(x),)+tuple(2*i-1 for i in x)+(0,0,0)
        t=(0,0,0,0,1,0,0)
        base=[(0,)*7]+[(1,)+point(y) for y in product((0,1),repeat=3)]
        candidates=[add(u,times(a,t)) for u in base for a in (0,1)]
        for sign in (-1,0,1):
            w=add(times(3,z),times(sign,(-x[0]*x[1],)+t[1:]))
            val=max(dot(w,u) for u in candidates)
            face={u for u in candidates if dot(w,u)==val}
            ends=(0,1) if not sign else (int(sign>0),)
            assert face=={add(times(a,t),times(b,(1,)+point(x)))
                          for a in ends for b in (0,1)}
    # Over a unit edge the added coordinate gives a diamond.
    diamond={(F(0),0),(F(1),0),(F(1,2),F(-1,2)),(F(1,2),F(1,2))}
    for s,t in product((-1,1), repeat=2):
        w=(s,t)
        vals={v:dot(v,w) for v in diamond}
        side={v for v in diamond if vals[v]==max(vals.values())}
        assert {v[0] for v in side}=={F(1,2),F(int(s>0))}


if __name__=="__main__":
    transverse()
    results=list(zip(*(frustum(d) for d in range(1,7))))
    print(*(sum(r) for r in results),
          "crossing labels, excluded chords, wall tests. 24 transverse tests and 4 sides.")
