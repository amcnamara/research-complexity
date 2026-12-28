"""The rank-four-preserving split, by full order-eight classes and by 16 masks."""
from collections import Counter
from itertools import permutations
from coefficients import layers, orders, ring, union, votes


def hits(g, r):
    a,b,c,_ = layers(g,r)
    k = a|b|{r}
    active = {x for x in a if len(g[x])>=2}
    u = {x for x in b if g[x]-a and active<=g[x]}
    p = {x for x in b if g[x]-a}-u

    def row(parents, spare):
        return (bool(u&parents),bool(u-parents),bool(p&parents),bool(p-parents),spare)

    literal, changed, full, split = set(),set(),[],[]
    for x in c:
        parents = g[x]&b
        spare = bool(g[x]-b)
        literal.add(row(parents,spare))
        if spare:
            full.append(parents)
        if spare and len(parents)==2 and parents<=p and len(p)>2:
            i,j = parents
            reach = {i}
            for _ in range(3):
                reach |= set().union(*(g[y] for y in reach))&k
            if j not in reach:
                split.extend(({i},{j}))
                changed.update((row({i},True),row({j},True)))
                continue
        changed.add(row(parents,spare))
        if spare:
            split.append(parents)
    assert literal==changed
    def ok(sets):
        return bool(sets) and bool(set.intersection(*sets))
    assert ok(full)==votes(g,r)[0]
    assert not ok(split) or ok(full)
    return ok(full),ok(split)


def winners(g):
    return tuple(tuple(i for i,v in enumerate(c) if v)
                 for c in zip(*(hits(g,r) for r in range(len(g)))))


def masks():
    base = [(0,1),(0,2),(1,3),(1,5),(2,4),(3,6),(4,6),(6,7)]
    extra = [(3,5),(3,7),(4,7),(5,7)]
    table={}
    for m in range(16):
        g=[set() for _ in range(8)]
        for a,b in base+[e for i,e in enumerate(extra) if m>>i & 1]:
            g[a].add(b)
            g[b].add(a)
        if max(map(len,g))>3 or hits(g,0)!=(True,False):
            continue
        table[m]=winners(g)
        if m==5:
            sym=[f for f in permutations(range(8))
                 if all({f[x] for x in g[i]}==g[f[i]] for i in range(8))]
            assert len(sym)==2
            print("automorphisms",sym)
    print("rooted cases",table)
    assert set(table)=={1,5,10,12,13}
    assert [m for m,(t,s) in table.items() if len(t)==4 or len(s)==4]==[5]


def all_hosts():
    for n,classes in orders():
        counts=Counter()
        for g,c in classes:
            t,s=winners(g)
            counts[len(t),len(s)]+=c
        loss=sum(v for (t,s),v in counts.items() if 2*t==n and 2*s!=n)
        gain=sum(v for (t,s),v in counts.items() if 2*t!=n and 2*s==n)
        common=counts[n//2,n//2] if n%2==0 else 0
        assert (loss,gain)==((20160,0) if n==8 else (0,0))
        print(n,"loss",loss,"gain",gain,"common",common)
    assert common==778680
    base=[2,2,1,3,1,2]
    sides=union(ring(base),ring(base)),ring(2*base)
    print("34-vertex pair", [tuple(map(len,winners(g))) for g in sides])


if __name__=="__main__":
    masks()
    all_hosts()
