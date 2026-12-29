"""A literal projection testing the proposed local deflection, without normalisation."""
from itertools import product
from collections import Counter
import balanced as c
from shared import shared

def lift(m):
    s,p=m
    corrected=s.copy()
    for i in (c.Q,c.B):
        a,b,_=s[i]
        corrected[i]=(a,b,c.AND)
    return [s+p,p+corrected]

def raw(h,x):
    return tuple(int(table[2*x[a]+x[b]]) for a,b,table in h)

def test(m,template,expected,wit=False):
    n=len(m[0])
    t=lift(m)
    # Every old slot occurs once, with the same value, in each target direction.
    assert len(c.encode(t))==4*n*(2*(2*n-1).bit_length()+4)
    for side in (c.S,c.P):
        names=[a for row in t[side] for a in row[:2]]
        assert Counter(names)==Counter({i:4 for i in range(n)})
        assert all(a<b<n and op[:2]!=op[2:] and op[::2]!=op[1::2]
                   for a,b,op in t[side])
    # First blocks force an old edge. Both extra blocks are then determined.
    old=c.edges(m,template,witness=wit)
    z=(0,)*n
    old.add((z,raw(m[c.S],z)))
    assert len(old)==expected
    f,g=t
    assert raw(g,z+z)==z+z and raw(f,z+z)!=z+z
    assert raw(g,raw(f,z+z))==z+z
    image={}
    for x,y in old:
        a=x+raw(g[n:],y)
        b=y+raw(f[n:],x)
        assert raw(f,a)==b and raw(g,b)==a
        assert image.setdefault(x,a)==a and image.setdefault(y,b)==b
    assert image[z]==z+z
    assert len(image)==len(set(image.values()))
    cuts=sum(a[c.Q]!=b[c.Q] for a,b in old)
    assert cuts==expected-1
    return cuts

def tests():
    counts=Counter()
    for h,col,level in product(range(2),repeat=3):
        t=shared(h,col,level,(None,None))
        for a,b in product(range(2),repeat=2):
            m=shared(h,col,level,(a,1-b))
            counts[test(m,t,1 if a==b else 3,True)]+=1
    t=c.build()
    # Four actual distinct readers at an interior ordinary name.
    f=lift(t)[0]
    assert [v for v,(a,b,_) in enumerate(f) if 36 in (a,b)]==[
        35,37,len(t[0])+35,len(t[0])+37]
    for h,g,col,d in product(range(2),repeat=4):
        pair=[(h,col,g,1-col,d),(g,1-col,h,col,1-d)]
        for a,b in product(range(2),repeat=2):
            m=c.build("pair",(pair,(a,b)))
            counts[test(m,t,1 if a==b else 3)]+=1
    print("normalisation test, total crossings and number of prints",dict(counts))
    print("target widths and print lengths",[(2*len(m[0]),len(c.encode(lift(m))))
         for m in (t,shared(0,0,0,(0,1)))])

if __name__=="__main__":
    tests()
