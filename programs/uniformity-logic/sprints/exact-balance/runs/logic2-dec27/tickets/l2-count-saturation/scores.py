"""Complete labelled class counts and independently checked rooted flags."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import sys

tickets=Path(__file__).resolve().parents[1]
six=tickets/"l2-count-six"
local=tickets/"l2-local-saturation"
for path,digest in [
    (six/"coefficients.py","c620166b5f9b7c219faa64af1f38d62eb9d73c8caef934e0de4dd9c92aac498e"),
    (local/"blocks.py","8b8ffb210fe38d3f7f02b9f6df5aed178687a83df0bc062da9c2fa8c6b65b829"),
    (local/"torus.py","04b8eac87a112748dfc9e02e6c5eb5bfab0f022d60760e71b8e990cde6876e76")
]:
    assert sha256(path.read_bytes()).hexdigest()==digest
sys.path[:0]=[str(six),str(local)]
from coefficients import canonical, orders, votes
from controls import layers
from blocks import witnesses, edge, chorded, twos
from torus import torus


def classes(limit=10):
    """Use the verified-by-digest generator through eight and continue insertion."""
    for n,table in orders():
        yield n,table
        if n>=limit:
            return
    for v in range(8,limit):
        nxt={}
        for g,count in table:
            free=[x for x,row in enumerate(g) if len(row)<3]
            for size in range(4):
                for chosen in combinations(free,size):
                    h=[row.copy() for row in g]+[set(chosen)]
                    for x in chosen:
                        h[x].add(v)
                    key=canonical(h,[list(range(v+1))])
                    nxt[key]=h,count+nxt.get(key,(None,0))[1]
        table=tuple(nxt.values())
        yield v+1,table


def flags(g,r):
    """Use three-step routes that end at distance three. Try every last edge."""
    close={r}|g[r]|set().union(*(g[a] for a in g[r]))
    routes={}
    for a in g[r]:
        for u in g[a]-{r}:
            for y in g[u]-close:
                for x in g[y]:
                    routes.setdefault(x,{}).setdefault(y,set()).add(a)
    full={x for x,p in routes.items() if p.keys()==g[x]}
    common={x for x in full if set.intersection(*routes[x].values())}
    return full,common


def stats(g):
    leaf=short=total=0
    weight=[1]
    for r in range(len(g)):
        full,common=flags(g,r)
        assert full==witnesses(g,r)
        assert bool(full)==votes(g,r)[3]
        a,b,c,d=layers(g,r)
        assert common=={x for x in d if g[x]<=c
                        and any(all(g[y]&g[u]&b for y in g[x]) for u in a)}
        leaf+=any(len(g[x])==1 for x in full)
        short+=bool(common)
        total+=bool(full)
        if full:
            # Wrong transform which selects one witnessing endpoint per root.
            m=len(full)
            weight=[(1-m)*i+m*j for i,j in zip(weight+[0],[0]+weight)]
    assert leaf<=short<=total
    return (leaf,short,total),weight


def direct():
    for n,table in classes():
        rows=Counter()
        bad=0
        for g,mass in table:
            v,wt=stats(g)
            rows[v]+=mass
            if not n%2 and len(wt)>n//2:
                bad+=mass*wt[n//2]
        p=[sum(m for k,m in rows.items() if k[2]==i) for i in range(n+1)]
        print(n,len(table),sum(p),p)
        print("common first misses",sum(m for (_,a,b),m in rows.items() if a!=b))
        if n%2:
            continue
        for i in (0,1):
            gain=sum(m for k,m in rows.items() if 2*k[2]==n and 2*k[i]!=n)
            loss=sum(m for k,m in rows.items() if 2*k[2]!=n and 2*k[i]==n)
            print(("leaf","common")[i],"middle",p[n//2]-gain+loss,"gain",gain,"loss",loss)
        print("per witness",bad)
        # Truncate after k additional selected roots, using the common vote as base.
        delta=[]
        for j in range(n+1):
            value=0
            for (_,a,b),m in rows.items():
                if 0<=n//2-a<=j<=b-a:
                    value+=m*comb(b-a,j)*comb(j,n//2-a)*(-1)**(j-n//2+a)
            delta.append(value)
        assert sum(delta)==p[n//2]
        print("increments",delta)
    for g in (twos(3),chorded(30)):
        print("targeted",len(g),stats(g)[0],"at zero",tuple(map(len,flags(g,0))))


if __name__=="__main__":
    direct()
