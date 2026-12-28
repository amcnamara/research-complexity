"""Finite checks for overlapping selections, three exits and the record projection."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations, product
from math import factorial

from cover import orders, pieces, region, six, union, votes
from coefficients import canonical
from mixed import data, match, signature

assert sha256((six / "joint.py").read_bytes()).hexdigest()==\
    "27b1c256f7e6f97655552f90270462ebbaebeabaf09ecb1487587f77a5645ee8"
from joint import ball, layers, old


def exits(g,t):
    return [(v,w) for v in t for w in g[v]-t]


def reach(g,t,start,drop=None):
    seen,stack={start},[start]
    while stack:
        u=stack.pop()
        for v in (g[u]&t)-seen:
            if old.edge(u,v)!=drop:
                seen.add(v)
                stack.append(v)
    return seen


def verify(g,t):
    assert reach(g,t,min(t))==t
    cut=exits(g,t)
    assert len(cut)<=3
    if len(cut)==3:
        ends={u for u,_ in cut}
        assert len(ends)==3
        for u in t:
            for v in g[u]&t:
                if u<v:
                    assert ends<=reach(g,t,min(ends),(u,v))
    return len(cut)


def regions(g,log):
    choices=[]
    for r,(first,second) in enumerate(data(g,len(g),list(map(len,g)))):
        assert (bool(first),bool(second))==votes(g,r)[::2]
        for kind,t in enumerate((first,second)):
            if t:
                q=verify(g,t)
                if kind:
                    _,k,w=region(g,r)
                    assert q<3 or (w==1 and k>1)
                    log["cover",k,w,q]+=1
                choices.append((r,kind,t))
    for (_,ka,a),(_,kb,b) in combinations(choices,2):
        if a & b and a-b and b-a:
            assert len(exits(g,a|b))<=2
            log["proper overlaps"]+=1
            if ka!=kb:
                log["proper mixed overlaps"]+=1
                if len(exits(g,a))==3 or len(exits(g,b))==3:
                    log["mixed at three"]+=1
    return choices


def comparisons(g):
    """All tests (8), with the original short comparisons read by equality."""
    tests=[]
    for r in range(len(g)):
        a,b,c,_=layers(g,r)
        k=a|b|{r}
        active={x for x in a if len(g[x])>=2}
        p={x for x in b if g[x]-a and not active<=g[x]}
        out={(x,y) for x in b for y in g[x]-k}
        adj={(x,y):{(u,z) for u,z in out if z==y and u in ball(g,[x],k,3)}
             for x,y in out}
        blocks=list(old.components(out,adj))
        for m in (2,3):
            for chosen in combinations(blocks,m):
                group=set.union(*chosen)
                src={x for x,y in group}
                deg={len(g[y]) for x,y in group}
                if not src<=p or len(src)!=len(group) or len(deg)!=1:
                    continue
                d,=deg
                if len(src)!=d and not (len(src)==len(p)==2 and d==3):
                    continue
                paths=[[(r,u,x,y) for u in a&g[x]] for x,y in sorted(group)]
                for arms in product(*paths):
                    tests.append((r,arms,len({y for x,y in group})==1))
    return tests


def project(g,parts,tests,log):
    universe=set(range(len(g)))
    bare=universe-set().union(*parts)
    live=set(bare)
    slots=dict.fromkeys(bare,0)
    for t in parts:
        cut=exits(g,t)
        bound=verify(g,t)
        log["piece",bound]+=1
        ends={u for u,v in cut}
        front=ball(g,ends,t,2)
        keep=ball(g,ends,t,5)
        for v in t-front:
            assert ball(g,[v],universe,3)<=t
        log["deep"]+=len(t-front)
        live.update(front)
        slots.update((x,i) for i,x in enumerate(sorted(keep)))
    q,m=old.collapse(g,parts,len(g))
    bundles=Counter(old.edge(m[x],m[y]) for x,y in old.pairs(g) if m[x]!=m[y])
    log["adjacent pieces"]+=sum(i<len(parts) and j<len(parts) for i,j in bundles)
    for b in (2,3):
        log["bundle",b]+=sum(h==b for h in bundles.values())
    h,m2,sl=old.quotient(q)
    ids=[m2[x] for x in m]
    fullslots={v:(slots[v],sl[m[v]]) for v in slots}
    assert len({(ids[v],fullslots[v]) for v in slots})==len(slots)
    for r in live:
        assert ball(g,[r],universe,3)<=slots.keys()
    for r,arms,want in tests:
        if r in live:
            how,yes=old.answer(h,ids,fullslots,arms)
            assert yes==want,(g,parts,r,arms,how,yes,want)
            log[how,yes]+=1
    log["partitions"]+=1
    log["outer roots"]+=len(live)


def exhaustive():
    log=Counter()
    for n,classes in orders():
        for g,mass in classes:
            hits=regions(g,log)
            tests=comparisons(g)
            distinct=set()
            for j in range(len(hits)+1):
                for sub in combinations(hits,j):
                    log["subsets"]+=1
                    partition=tuple(pieces(t for r,kind,t in sub))
                    if partition not in distinct:
                        distinct.add(partition)
                        project(g,partition,tests,log)
    assert log["proper mixed overlaps"] and log["adjacent pieces"]
    print("through eight",dict(log))


def gadget(k,w,shared=False):
    # Store the terminals for the three-exit cases in their attachment order.
    if shared:
        c=list(range(3,3+k))
        edges=[(0,1),(1,2)]+[(2,x) for x in c]
    else:
        c=list(range(3,3*k+1,3))
        edges=[e for x in c for e in ((0,x-2),(x-2,x-1),(x-1,x))]
    size=c[-1]+1+w
    cover=list(range(size-w,size))
    edges.extend(product(c,cover))
    return old.graph(size,edges),c,cover


def example(k,w):
    g,c,x=gadget(k,w)
    # At one source any further leaf there would itself be a cover.
    for v in (c+x if k>1 else x):
        while len(g[v])<3:
            g[v].add(len(g))
            g.append({v})
    return g


def prism(n,k):
    core,c,x=gadget(k,1)
    sites=2*n
    edges=[(i*n+j,i*n+(j+1)%n) for i in range(2) for j in range(n)]
    edges += [(j,n+j) for j in range(n)]
    port=[list(c+x)[:3] for _ in range(sites)]
    s=len(core)
    g=union(*([core]*sites))
    for u,v in edges:
        a,b=u*s+port[u].pop(),v*s+port[v].pop()
        g[a].add(b)
        g[b].add(a)
    return g,set(range(0,len(g),s))


def examples():
    log=Counter()
    for k,w in product((1,2,3),(1,2)):
        g=example(k,w)
        hits=regions(g,log)
        core,count,number=region(g,0)
        assert (count,number)==(k,w)
        print("sources, witnesses, cut",k,w,verify(g,core))
        tests=comparisons(g)
        project(g,[core],tests,log)
        project(g,pieces(t for r,i,t in hits),tests,log)
    for k,n in product((2,3),(3,5,17)):
        g,chosen=prism(n,k)
        hits=regions(g,log)
        parts=pieces(t for r,i,t in hits if i and r in chosen)
        assert len(parts)==2*n and all(len(exits(g,t))==3 for t in parts)
        tests=comparisons(g)
        project(g,parts,tests,log)
        project(g,pieces(t for r,i,t in hits if i==0 or r in chosen),tests,log)
    # Two distinct pieces joined by one triple bundle. Either type of vote
    # can also select its root when the two third-layer points share a parent.
    core,c,x=gadget(2,1,True)
    g=union(core,core)
    for v in c+x:
        w=v+len(core)
        g[v].add(w)
        g[w].add(v)
    hits=regions(g,log)
    subset=[t for r,i,t in hits if r in (0,len(core))]
    assert len(subset)==4
    parts=pieces(subset)
    assert len(parts)==2
    project(g,parts,comparisons(g),log)
    assert log["bundle",3]>0
    # Add a three-exit piece to a long strip of matched stars. The far
    # links survive as six-step tests in the same connected component.
    before=log["link",True]
    for k,n in product((2,3),(7,16,40)):
        core,c,x=gadget(k,1)
        g=union(core,old.strip(n))
        for i,v in enumerate((c+x)[:3]):
            u=len(core)+i+1
            g[v].add(u)
            g[u].add(v)
        assert region(g,0)[0]==set(range(len(core)))
        hits=regions(g,log)
        project(g,[region(g,0)[0]],comparisons(g),log)
    assert log["link",True]>before
    print("targeted",dict(log))


def triple():
    """All pairings of two selected six-vertex pieces with distinct terminals."""
    core,c,x=gadget(2,1,True)
    ends=tuple(c+x)
    codes=Counter()
    marks=[0,6]
    colours=[marks,[i for i in range(12) if i not in marks]]
    for perm in permutations(ends):
        g=union(core,core)
        for v,w in zip(ends,perm):
            g[v].add(w+6)
            g[w+6].add(v)
        hits=data(g,12,list(map(len,g)))
        selected=[t for r in marks for t in hits[r]]
        assert all(selected) and pieces(selected)==[set(range(6)),set(range(6,12))]
        codes[canonical(g,colours)]+=1
    assert sorted(codes.values())==[2,4]
    deg=[len(row)+int(v in ends) for v,row in enumerate(core)]
    port=signature(ends,(0,1,2),(0,0,0),deg,(3,3,3))
    ways=match((port,port))
    assert ways==6
    assembled=factorial(12)*360**2*ways//(2*factorial(6)**2)
    assert assembled==sum(factorial(12)//(8//v) for v in codes.values())==359251200
    print("triple restricted",assembled)


if __name__=="__main__":
    exhaustive()
    examples()
    triple()
