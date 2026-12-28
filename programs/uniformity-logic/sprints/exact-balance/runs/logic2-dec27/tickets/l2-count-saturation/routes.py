"""Evaluate the two restricted votes by projections, then compare all full coefficients."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import comb
import sys

from scores import classes, flags, witnesses, tickets, torus, chorded, twos
contacts=tickets/"l2-count-contacts"
assert sha256((contacts/"records.py").read_bytes()).hexdigest()==\
       "8839afb99b354be16551a5647370a9f335b2d81d273654137f213de82eeef98b"
sys.path.insert(0,str(contacts))
from records import low, squares, answer


def passes(g):
    ids=list(range(len(g)))
    slots=[() for _ in g]
    h=g
    for change in (low,low,low,squares):
        h,step=change(h)
        used=Counter()
        inside=[]
        for v in step:
            inside.append(used[v])
            used[v]+=1
        slots=[s+(inside[i],) for s,i in zip(slots,ids)]
        ids=[step[i] for i in ids]
    assert len(set(zip(ids,slots)))==len(g)
    return h,ids,slots


def walks(g,r):
    close={r}|g[r]|set().union(*(g[a] for a in g[r]))
    for a in g[r]:
        for b in g[a]-{r}:
            for c in g[b]-close:
                for x in g[c]:
                    yield r,a,b,c,x


def candidates(g,r):
    words=list(walks(g,r))
    # The remaining colours of an endpoint in the proof are just its ports.
    for d in range(1,4):
        for paths in combinations([p for p in words if len(g[p[-1]])==d],d):
            last={sorted(g[p[-1]]).index(p[-2]) for p in paths}
            if len(last)==d:
                yield paths


def small(g,p,q):
    # Only used across different first steps.
    return p[2]==q[2] or sum(len(g[v])==3 for v in p+q[-2:0:-1])<=5


def compare(g,ids,slots,p,q):
    # Equality of the two-step prefixes and of the remaining suffixes.
    if p[2]==q[2]:
        return p[-1]==q[-1]
    if not small(g,p,q):
        return False
    def length(path):
        return sum(ids[x]!=ids[y] for x,y in zip(path,path[1:]))
    return (length(p)+length(q)<=5 and ids[p[-1]]==ids[q[-1]]
            and slots[p[-1]]==slots[q[-1]])


def connected(paths,test):
    seen={paths[0]}
    for _ in range(len(paths)-1):
        seen|={p for p in paths if any(p[1]!=q[1] and test(p,q) for q in seen)}
    return len(seen)==len(paths)


def verify(g,log):
    h,ids,slots=passes(g)
    histogram=Counter()
    for r in range(len(g)):
        real,common=flags(g,r)
        projected=set()
        found=set()
        actual=set()
        for paths in candidates(g,r):
            ends={p[-1] for p in paths}
            yes=len(ends)==1
            if yes:
                assert ends<=real
            one=len({p[1] for p in paths})==1
            if one:
                if len(paths)>1:
                    how,ok=answer(h,ids,slots,[p[1:] for p in paths])
                    assert (ok and how!='link')==yes
                    log["common",len(paths),how,yes]+=1
                if yes:
                    found.update(ends)
                good=one
                hit=yes
            else:
                good=connected(paths,lambda p,q:small(g,p,q))
                hit=connected(paths,lambda p,q:compare(g,ids,slots,p,q))
                assert hit==(good and yes)
                log["cross",len(paths),good,yes]+=1
            if hit:
                projected.update(ends)
            if yes and good:
                actual.update(ends)
        assert found==common and projected==actual
        assert common<=actual<=real==witnesses(g,r)
        if real-actual:
            # A missing witness really uses a simple 8-cycle with 6+ cubic sites.
            for x in real-actual:
                ps=[p for p in walks(g,r) if p[-1]==x]
                assert any(p[1]!=q[1] and p[3]!=q[3] and not small(g,p,q)
                           and len(set(p+q))==8 for p,q in combinations(ps,2))
        histogram[bool(common),bool(actual),bool(real)]+=1
    return tuple(sum(k[i]*v for k,v in histogram.items()) for i in range(3))


def incremental(rows,n):
    # Switch from the stronger projected rule to the true vote.
    def term(j,a,b):
        t=n//2-a
        if not 0<=t<=j<=b-a:
            return 0
        return comb(b-a,j)*comb(j,t)*(-1)**(j-t)
    return [sum(m*term(j,a,b) for (_,a,b),m in rows.items()) for j in range(n+1)]


def run():
    log=Counter()
    for n,table in classes():
        rows=Counter()
        for g,mass in table:
            rows[verify(g,log)]+=mass
        print(n,"different",sum(m for (c,a,b),m in rows.items() if a!=b))
        if n%2:
            continue
        gain=sum(m for (c,a,b),m in rows.items() if 2*b==n and 2*a!=n)
        loss=sum(m for (c,a,b),m in rows.items() if 2*a==n and 2*b!=n)
        delta=incremental(rows,n)
        assert sum(delta)-delta[0]==gain-loss
        print("strong middle",delta[0],"gain",gain,"loss",loss,"increments",delta)
    print("small",dict(log))
    extra=Counter()
    for h in [twos(3),chorded(30),torus(10)[0]]:
        print("targeted",len(h),verify(h,extra))
    print("larger",dict(extra))


if __name__=="__main__":
    run()
