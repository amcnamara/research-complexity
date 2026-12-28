"""Replay cubic six-face enumeration, the residual correction and a connected family."""
from collections import defaultdict
from math import factorial

from flat import periods, indexer, canonical, wins, join
from growth import cycles, edges
from scores import edge, chorded, layers, witnesses
from blocks import cycle, disjoint


def from_period(p):
    a,b,d=p
    site=indexer(p)
    g=[set() for _ in range(2*a*d)]
    for i in range(a):
        for j in range(d):
            u=site(i,j,0)
            for x,y in ((i,j),(i+1,j),(i,j+1)):
                v=site(x,y,1)
                if v in g[u]:
                    return None
                edge(g,u,v)
    return g


def hexagons(g):
    if not g or any(len(row)!=3 for row in g):
        return None
    C=cycles(g)
    if any(len(c)<6 for c in C):
        return None
    F=[list(c) for c in C if len(c)==6]
    if len(F)*2!=len(g):
        return None
    seen={(x,min(f[i-1],f[(i+1)%6]),max(f[i-1],f[(i+1)%6]))
          for f in F for i,x in enumerate(f)}
    if len(seen)!=3*len(g):
        return None
    return F


def starts(F):
    for i,f in enumerate(F):
        for row in (f,f[::-1]):
            for j in range(6):
                yield i,row[j:]+row[:j]


def automorphisms(g,F):
    # Each image of a directed first face gives at most one automorphism.
    index=defaultdict(list)
    for j,f in enumerate(F):
        for pair in edges(f):
            index[pair].append(j)
    for i,row in starts(F):
        image=dict(zip(F[0],row))
        ok=True
        known={0:i}
        queue=[0]
        for j in queue:
            for x,y in edges(F[j]):
                k,=[r for r in index[x,y] if r!=j]
                if k in known:
                    continue
                tx,ty=image[x],image[y]
                other=[r for r in index[tuple(sorted((tx,ty)))] if r!=known[j]]
                if len(other)!=1:
                    ok=False
                    break
                known[k]=other[0]
                queue.append(k)
                def orient(f,u,v):
                    r=f.index(u)
                    d=1 if f[(r+1)%6]==v else -1
                    return [f[(r+d*t)%6] for t in range(6)]
                for u,v in zip(orient(F[k],x,y),orient(F[known[k]],tx,ty)):
                    if image.setdefault(u,v)!=v:
                        ok=False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok and len(set(image.values()))==len(g) and all(
            {image[y] for y in row}==g[image[x]] for x,row in enumerate(g)):
            yield [image[x] for x in range(len(g))]


def quotient(g,sigma):
    if not all(y!=x and sigma[y]==x for x,y in enumerate(sigma)):
        return None
    mins=[x for x,y in enumerate(sigma) if x<y]
    number={x:i for i,x in enumerate(mins)}
    def block(x):
        return number[min(x,sigma[x])]
    h=[{block(y) for y in g[x]} for x in mins]
    if any(i in row for i,row in enumerate(h)):
        return None
    return h


def catalog(f):
    direct,half={},{}
    for p in periods(f,flat=False):
        g=from_period(p)
        F=hexagons(g)
        if not F:
            continue
        code,k=canonical(F,starts(F))
        if code in direct:
            continue
        autos=list(automorphisms(g,F))
        assert len(autos)==k
        direct[code]=k
        for sigma in autos:
            h=quotient(g,sigma)
            H=hexagons(h)
            if H:
                key,m=canonical(H,starts(H))
                assert half.setdefault(key,m)==m
    return direct,half


def cyclic(p):
    g=from_period((p,p-4,1))
    F=hexagons(g)
    assert F
    for x in range(len(g)):
        assert wins(g,x,set())==(True,False,False,False)
    key,k=canonical(F,starts(F))
    assert k==len(list(automorphisms(g,F)))
    print("three shifts",p,"faces",len(F),"aut",k)


def pattern(h):
    g=[set() for _ in range(6*h)]
    for i in range(3*h):
        for j in (i,i+1,i-(6 if i%3==0 else 3)):
            edge(g,2*i,2*(j%(3*h))+1)
    assert not hexagons(g)
    for r in range(len(g)):
        a,b,c,d=layers(g,r)
        j=r//2
        assert len(b)==6 and len(c)==(12,10,11)[(-j if r%2 else j)%3]
        assert wins(g,r,set())==(True,False,False,False)
    assert [witnesses(g,2*i) for i in range(3)]==[{len(g)-4,10},{6},{8}]
    print("period three",h,"missed",len(g))


def linked(k):
    # Each eight-cycle has six attachment points to long paths.
    # Pair two of these to the previous and next blocks, and the rest locally.
    g=disjoint(*(cycle(8) for _ in range(k)))
    for i in range(k):
        t=8*i
        join(g,t,8*((i+1)%k)+1,9)
        join(g,t+2,t+3,9)
        join(g,t+4,t+5,9)
    assert len(g)==32*k
    assert sum(wins(g,r,set())[0] for r in range(len(g)))==2*k
    assert not any(wins(g,r,set())[1] for r in range(len(g)))
    print("linked",k,len(g),"residual",2*k)


if __name__=="__main__":
    for f in (15,20,24,30):
        direct,_=catalog(f)
        _,half=catalog(2*f)
        assert all(half[c]==direct[c] for c in direct.keys()&half.keys())
        total=direct|half
        mass=sum(factorial(2*f)//k for k in total.values())
        print("n",2*f,"translation",len(direct),"additional",len(total)-len(direct),
              "labelled mass",mass)
    for p in (67,71,73):
        cyclic(p)
    for h in (17,23,40,101):
        pattern(h)
    for k in (1,3,17):
        linked(k)
    for n in (30,36,40):
        h=chorded(n)
        assert not hexagons(h)
        assert all(wins(h,x,set())==(True,False,False,False) for x in range(n))
