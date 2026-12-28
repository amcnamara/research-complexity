"""Finite controls for the rim construction and the named-extension equations."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import sys

here=Path(__file__).resolve()
source=here.parents[5]/"bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree"
assert sha256((source/"ports.py").read_bytes()).hexdigest()==\
    "16e28bd0933705a6cadd44345012c3dc31d2a22a68a6797e33790836f56be456"
sys.path.insert(0,str(source))
from ports import make, size


def distances(g,x,r):
    dist={x:0}
    order=[x]
    for u in order:
        if dist[u]<r:
            for v in g[u]:
                if v not in dist:
                    dist[v]=dist[u]+1
                    order.append(v)
    return dist


def ball(g,x,r):
    hit=distances(g,x,r)
    return {u:frozenset(v for v in g[u] if v in hit) for u in hit}


def induced_test():
    # A missing rim edge may not be filled in by another observation.
    tri=[{1,2},{0,2},{0,1}]
    path=[{1,2},{0},{0}]
    assert ball(path,0,1).keys()==ball(tri,0,1).keys()
    assert ball(path,0,1)!=ball(tri,0,1)


def ray(p):
    # The narrow periodic strip has the identical vertical ray. Only its port
    # geometry is used. No assertion that the strip is a balanced history.
    D=2*p+1
    R=10*size(p)*(2+5)
    top=R//D+3
    height=2*top+3
    g,blocks=make([p-11]*height,list(range(height)),[(i+1)%height for i in range(height)],p)
    x=blocks[0][0]
    y=blocks[top][0]
    dist=distances(g,x,(top+3)*D)
    assert dist[y]==(top+2)*D
    chain=[y]
    while chain[-1]!=x:
        u=chain[-1]
        pred=[v for v in g[u] if dist[v]+1==dist[u]]
        assert len(pred)==1
        chain.append(pred[0])
    chain.reverse()
    tails={v for _,tail,_ in blocks for v in tail}
    for i in range(D,R+1):
        u=chain[i]
        assert u not in tails and dist[u]==i
        assert [v for v in g[u] if dist[v]<=i]==[chain[i-1]]
    b=ball(g,x,R)
    end=chain[R]
    # Glue two copies at precisely the common losing rim name.
    delta=len(g)
    new=lambda u: u if u==end else u+delta
    other={new(u):frozenset(new(v) for v in nb) for u,nb in b.items()}
    joint=b|other
    joint[end]=b[end]|other[end]
    assert len(joint[end])==2 and max(map(len,joint.values()))<=3
    assert ball(joint,x,R)==b and ball(joint,new(x),R)==other
    assert set(b)&set(other)=={end}
    print("arm, R, ball, union",p,R,len(b),len(joint))


def matchings():
    # The ordered intersection data alone is invariant under name changes.
    for m in range(1,8):
        codes=set()
        for sigma in permutations(range(m)):
            balls=[{i,i+2*m} for i in range(m)]+[{i+m} for i in range(m)]
            for i,j in enumerate(sigma):
                balls[m+j].add(2*m+i)
            code=tuple((u,v) for u,v in combinations(range(2*m),2) if balls[u]&balls[v])
            assert code==tuple((u,m+j) for u,j in enumerate(sigma))
            codes.add(code)
        assert len(codes)==factorial(m)
    print("ordered matching classes at 14 centres",len(codes))


def orbit_equations():
    # Tiny symmetric fixture. Sole isolate 0, other winners 1,2 by colour.
    # The graph is the path 1-3-4-2-5 plus 0. Its two middle-colour
    # representatives have the same row, so insertion includes a tie.
    n=6
    names=list(range(n))
    group=[(0,*a,*b) for a in permutations((1,2)) for b in permutations((3,4,5))]
    path=[1,3,4,2,5]
    rows={1:1,2:2,3:0,4:0,5:3}
    def records(walk):
        g=[set() for _ in names]
        for i,j in zip(path,path[1:]):
            g[walk[i]].add(walk[j])
            g[walk[j]].add(walk[i])
        return g,{walk[i]:r for i,r in rows.items()}
    def event(g,level,query):
        order=sorted({level[x] for x in query if x in level})
        return tuple((x,order.index(level[x]) if x in level else -1,
                      tuple(sorted((u,tuple(sorted(nb))) for u,nb in ball(g,x,1).items())))
                     for x in sorted(query))
    def restrict(E,A):
        kept=[(x,t,b) for x,t,b in E if x in A]
        levels=sorted({t for x,t,b in kept if t>=0})
        return tuple((x,levels.index(t) if t>=0 else -1,b) for x,t,b in kept)
    def rename(E,w):
        return tuple(sorted((w[x],t,tuple(sorted((w[u],tuple(sorted(w[v] for v in nb)))
                          for u,nb in b))) for x,t,b in E))
    def typ(b):
        # The rooted types of induced path balls of radius one.
        return len(b)
    h=Counter({1:1,2:2,3:3})
    weights={}
    orbit={}
    sets=[A for r in range(5) for A in combinations(names,r)]
    samples=[records(w) for w in group]
    for A in sets:
        ct=Counter(event(g,t,A) for g,t in samples)
        weights[A]={E:Fraction(count,len(group)) for E,count in ct.items()}
        for E,val in weights[A].items():
            key=min(rename(E,w) for w in group)
            assert orbit.setdefault(key,val)==val
    rows_checked=multi=0
    for A in sets:
        if len(A)>=4:
            continue
        for E,val in weights[A].items():
            totals=defaultdict(Fraction)
            for x in set(names)-set(A):
                finer=tuple(sorted((*A,x)))
                keys=[]
                for F in weights[finer]:
                    if restrict(F,A)!=E:
                        continue
                    key=min(rename(F,w) for w in group)
                    keys.append(key)
                    totals[typ(next(b for y,t,b in F if y==x))]+=orbit[key]
                assert sum(orbit[key] for key in keys)==val
                multi+=len(keys)>len(set(keys))
                rows_checked+=1
            seen=Counter(typ(b) for x,t,b in E)
            for T in h:
                assert totals[T]==(h[T]-seen[T])*val
                rows_checked+=1
    assert multi
    print("probabilities, orbits, rows, repeated indices",sum(map(len,weights.values())),
          len(orbit),rows_checked,multi)


if __name__=="__main__":
    induced_test()
    for length in [11,12,17]:
        ray(length)
    matchings()
    orbit_equations()
