"""Finite tests for the repeated traversal with compulsory earlier contacts."""
from collections import Counter
from itertools import product

stats = Counter()


def tree(n,s):
    links=[[] for _ in range(n)]
    code=list(s)
    live=set(range(n))
    for _ in range(n-2):
        v=min(live-set(code))
        live.remove(v)
        u=code.pop(0)
        links[v].append(u)
        links[u].append(v)
    a,b=sorted(live)
    links[a].append(b)
    links[b].append(a)
    return links


def tour(g,reverse):
    leaves={i for i,v in enumerate(g) if len(v)==1}
    # Contract each leaf detour to an arrow between blocks.
    nxt={}
    link={}
    demand=set()
    gaps=set()
    for v,t in enumerate(g):
        if v in leaves:
            continue
        order=sorted(t,reverse=bool(v%2) and reverse)+[None,None]
        first, last = [], []
        for j,u in enumerate(order):
            a=(v,j,0)
            if u is None:
                b=a
            else:
                b=(v,j,1)
                link[v,u]=(b,a)  # incoming from the tree, outgoing to the tree
            first.append(a)
            last.append(b)
        demand.add(first[-1])
        for j,x in enumerate(first):
            nxt[last[j-1]]=x
            gaps.add(last[j-1])
    detours=set()
    for (v,u),(a,b) in link.items():
        if u in leaves:
            nxt[b]=a
            detours.add(b)
        else:
            nxt[b]=link[u,v][0]
    assert len(detours)==len(leaves)
    assert set(nxt)==set(nxt.values())
    assert gaps>=demand
    for end in demand:
        order=[]
        v=nxt[end]
        while v not in order:
            order.append(v)
            v=nxt[v]
        assert v==order[0] and order[-1]==end and len(order)==len(nxt)
        reached=set()
        for pos,x in enumerate(order):
            if x in demand:
                # h=0, start is 1, active demand is 0.
                # Each earlier detour admits a single mismatch
                # with all earlier and later demands flexible.
                for w in reached:
                    broken=order.index(w)
                    z=[int(i<=broken) for i in range(len(order))]
                    assert z[0]==1 and z[pos]==0
                    assert [i for i in range(pos) if z[i]!=z[i+1]]==[broken]
                    stats['forced request pairs'] += 1
                stats['stages'] += 1
            if x in detours:
                reached.add(x)
        assert reached==detours
        stats['paths'] += 1
    stats['oriented trees'] += 1


def colours():
    # Exhaust every 2-by-2 pair of Boolean colour tests on two
    # rows and two columns with the corresponding signs prescribed.
    for row,col in product(product(range(2),repeat=2),repeat=2):
        places=[(a,b,x) for a,b in product(range(2),repeat=2)
                for x in range(4) if (row[x]!=a if x<2 else col[x-2]!=b)]
        for alt in product(range(2),repeat=len(places)):
            value=dict(zip(places,alt))
            def sep(x):
                return any(all(value.get((a,b,x),x<2) for b in range(2))
                           for a in range(2))
            assert list(map(sep,range(4)))==[1,1,0,0]
            stats['assemblies'] += 1


if __name__=='__main__':
    for n in range(3,7):
        for s in product(range(n),repeat=n-2):
            for reverse in (False,True):
                tour(tree(n,s),reverse)
    colours()
    print(dict(stats))
