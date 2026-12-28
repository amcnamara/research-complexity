"""Check exceptional equality tests on actual graphs, including the order-eight control."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import sys

tickets = Path(__file__).resolve().parents[1]
for f, h in {
    'l2-local-split/checks.py': '0aff9a10210bd8eeb0aa39a11311b2609363f96103189528ea51eab28e54cf15',
    'l2-local-split/projection.py': 'c7829671e733008d307c5ce8703e70c36bccabe0a57010b15249430043e16773',
    'l2-count-four/difference.py': '24085df801bf25ac498cc6a0b7acc4aab87da68611fca8f59d0cb8c19d8874f5',
    'l2-count-four/direct.py': '7e7d93933fe69fc8d2ac69059efe01031149f77b3704d3a40ce2642ef0622b3f'
}.items():
    assert sha256((tickets / f).read_bytes()).hexdigest() == h
sys.path[:0] = [str(tickets / 'l2-local-split'), str(tickets / 'l2-count-four')]
from projection import collapse, components, cycles, pairs, low, edge, graph
from checks import paired, ladder, strip, sites, record, discovered
from difference import score
from direct import canonical


def patches(g, first):
    adj = defaultdict(set)
    def add(a,b):
        adj[a].add(b)
        adj[b].add(a)
    for c in cycles(g,3):
        for a,b in combinations(c,2):
            add(a,b)
    twins = defaultdict(list)
    if first:
        for a,v in enumerate(g):
            if len(v)==3:
                twins[tuple(sorted(v))].append(a)
        for v,x in twins.items():
            if len(x)>1:
                for a,b in product(v,x):
                    add(a,b)
    pieces = list(components(adj,adj))
    assert all(len(s)<=14 for s in pieces)
    return collapse(g, pieces, 14)


def squares(g):
    adj = defaultdict(set)
    multiplicity = Counter()
    family = []
    for c in cycles(g,4):
        if len(c)==4:
            es = {edge(a,b) for a,b in zip(c, c[1:]+c[:1])}
            family.append(es)
            for a,b in es:
                adj[a].add(b)
                adj[b].add(a)
                multiplicity[a,b]+=1
    groups = []
    for s in components(adj,adj):
        fs = [c for c in family if min(c)[0] in s]
        if len(fs)==1:
            first = min(fs[0])
            rungs = {first} | {e for e in fs[0] if not set(e).intersection(first)}
        else:
            rungs = {(x,y) for x,y in set.union(*fs)
                     if multiplicity[x,y]==2 or multiplicity[x,y]==1 and len(adj[x])==len(adj[y])==2}
        if (Counter(x for e in rungs for x in e)==Counter(s)
                and all(len(c&rungs)==2 for c in fs)):
            groups.extend(sorted(rungs))
        else:
            assert len(s)<=68 and sum(3-len(adj[x]) for x in s)<=3
            groups.append(sorted(s))
    h,m = collapse(g, groups, 68)
    assert all(any(m[x]==m[y] for x,y in c) for c in family)
    return h,m


def quotient(g):
    ids = list(range(len(g)))
    slots = [() for _ in g]
    for f in (lambda a:patches(a,True),low,low,lambda a:patches(a,False),low,squares,low):
        g,m = f(g)
        inside = Counter()
        ranks = []
        for y in m:
            ranks.append(inside[y])
            inside[y] += 1
        slots = [old+(ranks[i],) for i,old in zip(ids, slots)]
        ids = [m[i] for i in ids]
    assert len(set(zip(ids,slots))) == len(ids)
    return g,ids,slots


def short(path, other):
    assert path[0]==other[0] and len(path)+len(other)-2<=5
    return path[-1]==other[-1]


def answer(h,ids,slots,arms):
    if len({slots[a[-1]] for a in arms})!=1:
        return 'slot',False
    paths = []
    for arm in arms:
        p = []
        for x in arm:
            if not p or p[-1]!=ids[x]:
                p.append(ids[x])
        paths.append(p)
    v = paths[0][0]
    small = [[v]]+[[v,x] for x in h[v]]+[[v,x,y] for x in h[v] for y in h[x]]
    if any(all(short(p,q) for p in paths) for q in small):
        return 'short',True
    if len(paths)==2:
        p,q = paths
        if len(p)==len(q)==4:
            for i in (1,2):
                if short(p[:i+1],q[:i+1]) and short(p[i:],q[i:]):
                    return 'repeat',True
        return 'pair',False
    if all(len(p)==4 for p in paths) and len({x for p in paths for x in p[1:3]})==6:
        return 'link',len({p[-1] for p in paths})==1
    return 'other',False


def check(g,stats):
    h,ids,slots=quotient(g)
    stats['graphs']+=1
    stats['roots']+=len(g)
    bits=[]
    for r,a in enumerate(g):
        k, rows = record(g,r)
        b = k-a-{r}
        active = {y for y in a if len(g[y])>=2}
        full = {y for y in b if active<=g[y] and g[y]-a}
        partial = {y for y in b if y not in full and g[y]-a}
        out = {(x,y) for x in b for y in g[x]-k}
        adj = defaultdict(set)
        for x,y in out:
            reach={x}
            for _ in range(3):
                reach |= k & set().union(*(g[v] for v in reach))
            # A common end here is a short test as in records.md.
            adj[x,y] |= {(v,z) for v,z in out if y==z and v in reach}
        blocks = list(components(out,adj))
        used,groups=set(),[]
        for m in (2,3):
            for chosen in combinations(range(len(blocks)),m):
                union = set.union(*(blocks[i] for i in chosen))
                src = {x for x,y in union}
                degrees = {len(g[y]) for x,y in union}
                if len(src)!=len(union) or len(degrees)!=1 or not src<=partial:
                    continue
                d, = degrees
                if not (len(src)==d or len(src)==len(partial)==2 and d==3):
                    continue
                accepted = len({y for x,y in union})==1
                for arms in product(*[[(r,z,x,y) for z in a&g[x]] for x,y in sorted(union)]):
                    how,ok=answer(h,ids,slots,arms)
                    assert ok==accepted,(r,g,h,ids,arms,how,ok)
                    stats[how,ok]+=1
                if accepted:
                    assert used.isdisjoint(chosen)
                    used.update(chosen)
                    groups.append(union)
        groups += [c for i,c in enumerate(blocks) if i not in used]
        seen=set()
        for c in groups:
            s={x for x,y in c}
            y=next(iter(c))[1]
            seen.add((bool(s&full), bool(full-s), bool(s&partial), bool(partial-s),
                      len(s)<len(g[y])))
        assert seen==rows
        bits.append(not a or any(not row[-1] for row in seen))
    return sum(bits)


def comparison():
    stats = Counter()
    classes={(): ([],1)}
    for i in range(8):
        nxt={}
        for g,mass in classes.values():
            spare=[x for x in range(i) if len(g[x])<3]
            for j in range(4):
                for friends in combinations(spare,j):
                    k=[v.copy() for v in g]+[set(friends)]
                    for v in friends:
                        k[v].add(i)
                    code=canonical(k,[list(range(i+1))])
                    nxt[code]=k,mass+nxt.get(code,(None,0))[1]
        classes=nxt
    bins=Counter()
    for g,mass in classes.values():
        full=check(g,stats)
        old=sum(score(g,r)[1] for r in range(8))
        bins[(full==4,old==4)]+=mass
    assert sum(bins.values())==5651384
    assert bins[True,False]==294840 and bins[False,True]==107520
    print('order 8',len(classes),dict(bins),dict(stats))


if __name__=='__main__':
    comparison()
    stats=Counter()
    stop=int(sys.argv[1]) if len(sys.argv)>1 else 9
    for n in range(1,stop+1):
        for g in discovered(n):
            check(g,stats)
    print('through',stop,dict(stats))
    extra=Counter()
    for n in [5,6,7,12,13,14,53,80]:
        for k in (0,1,2):
            check(ladder(n,k),extra)
        check(strip(n),extra)
        check(strip(n,True,(1,2,0)),extra)
    for n in (4,6):
        base = graph(n, [(x,y) for x,y in combinations(range(n),2)
                         if n==4 or x<3<=y])
        check(sites(base),extra)
        for twist in range(1<<len(pairs(base))):
            check(paired(twist,base),extra)
    assert extra['link',True]>0 and extra['link',False]>0
    print('targeted',dict(extra))
