"""Check the bound component by component and check reconstruction by path instructions."""
from collections import Counter
from random import Random
from scores import edge, torus, chorded, twos, classes, witnesses


def base():
    g=[set() for _ in range(17*16)]
    for i in range(17):
        for j in range(1,16):
            edge(g,i*16+j,i*16+j//2)
        for j in range(8,16):
            step=(1,4)[j%2]
            edge(g,i*16+j,((i+step)%17)*16+j)
    return g


def lift(g,m,rand):
    h=[set() for _ in range(len(g)*m)]
    for u,row in enumerate(g):
        for v in sorted(row):
            if u<v:
                order=list(range(m))
                rand.shuffle(order)
                for k,l in enumerate(order):
                    edge(h,u*m+k,v*m+l)
    return h


def edges(cycle):
    return [(min(v,cycle[i-1]),max(v,cycle[i-1])) for i,v in enumerate(cycle)]


def cycles(g):
    def visit(path):
        u=path[-1]
        if len(path)>2 and path[0] in g[u] and path[1]<u:
            yield tuple(path)
        if len(path)<8:
            for v in g[u]:
                if v>path[0] and v not in path:
                    yield from visit(path+[v])
    return [c for v in range(len(g)) for c in visit([v])]


def encode(g,listed):
    # Store both endpoint instructions for each omitted edge.
    names=[sorted(row) for row in g]
    known=set()
    kept=[]
    ins={}
    for c in sorted(listed,key=len):
        es=edges(c)
        fresh=sorted(set(es)-known)
        if not fresh:
            continue
        kept.append(c)
        known.update(es)
        i=es.index(fresh[0])
        path=c[i:]+c[:i]
        for p in [path,path[::-1]]:
            a,b=p[0],p[-1]
            walk=tuple(names[v].index(w) for v,w in zip(p,p[1:]))
            ins[a,names[a].index(b)]=walk,names[b].index(a)
    direct={(a,i):(b,names[b].index(a)) for a,row in enumerate(names)
            for i,b in enumerate(row) if (a,i) not in ins}
    assert decode(direct,ins,list(map(len,g)))==names
    return kept,known


def decode(pairs,ins,degrees):
    out=pairs.copy()
    while len(out)<len(pairs)+len(ins):
        start=len(out)
        for (a,i),(walk,j) in reversed(list(ins.items())):
            if (a,i) in out:
                continue
            x=a
            for k in walk:
                if (x,k) not in out:
                    break
                x,_=out[x,k]
            else:
                assert (x,j) in ins and (x,j) not in out
                out[a,i]=(x,j)
                out[x,j]=(a,i)
        assert len(out)>start
    return [[out[v,i][0] for i in range(d)] for v,d in enumerate(degrees)]


def verify(g,log):
    allcycles=cycles(g)
    evens=[c for c in allcycles if len(c)%2==0]
    kept,known=encode(g,evens)
    squares=set().union(*(set(c) for c in evens if len(c)==4))
    h=[set() for _ in g]
    for u,v in known:
        edge(h,u,v)
    assert all(set(edges(c))<=known for c in evens)
    active=[witnesses(g,r) for r in range(len(g))]
    leaves={v for v,row in enumerate(g) if len(row)==1}
    b=sum(bool(x) for x in active)
    b1=sum(bool(x&leaves) for x in active)
    assert b1<=8*len(leaves)
    unseen={v for v,row in enumerate(h) if row}
    charged=set()
    while unseen:
        stack=[min(unseen)]
        part=set()
        while stack:
            u=stack.pop()
            if u in part:
                continue
            part.add(u)
            stack.extend(h[u]-part)
        unseen-=part
        j=sum(c[0] in part for c in kept)
        t=len(part)
        s=len(squares&part)
        d=sum(len(g[x])==2 for x in part)
        assert t+s<=7*j+1
        # Check even if EVERY root eligible to charge this component does so.
        roots={r for r,x in enumerate(active) if x&part}
        charged.update(roots)
        cubic=set()
        for x in part:
            outside={r for r in roots-part if x in active[r]}
            if len(g[x])==2:
                assert len(outside)<=4
                log["degree two",bool(outside)]+=1
            else:
                cubic.update(outside)
            if any(x in active[r] for r in roots):
                assert g[x]<=h[x]
        assert len(cubic)<=s
        log["external cubic roots"]+=len(cubic)
        assert 20*len(roots)<=79*(2*j+d)
        log["clusters",min(2,j)]+=1
    assert all(not x or x&leaves or r in charged for r,x in enumerate(active))
    assert 20*(b-b1)<=79*(2*len(kept)+sum(len(row)==2 for row in g))
    return len(allcycles),b,b1


def run():
    seed=Random(128)
    log=Counter()
    g=base()
    assert sum(map(len,g))==782
    for m in (1,2,5):
        h=lift(g,m,seed)
        assert verify(h,log)==(0,136*m,136*m)
        assert all(bool(witnesses(h,r))==(r//m%16>=8) for r in range(len(h)))
    print("tested lifts",len(g),2*len(g),5*len(g))
    for n,table in classes(8):
        for h,mass in table:
            verify(h,log)
    far=[set() for _ in range(9)]
    # Root 0 is outside the even cycles and reaches cubic witness 7.
    for v,w in [(0,1),(1,2),(1,3),(2,4),(2,5),(3,6),(4,7),(5,7),(6,7),(0,8)]:
        edge(far,v,w)
    assert witnesses(far,0)=={7}
    for h in [far,chorded(30),twos(3),torus(10)[0]]:
        verify(h,log)
    for i in range(256):
        n=seed.randint(9,64)
        h=[set() for _ in range(n)]
        pool=list(range(n))*3
        seed.shuffle(pool)
        for a,b in zip(pool[::2],pool[1::2]):
            if a!=b and a not in h[b]:
                edge(h,a,b)
        verify(h,log)
    assert log["external cubic roots"]>0
    print(dict(log))


if __name__=="__main__":
    run()
