"""Recover the selected moments by exposing the required edges and filling the rest."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb
from scores import classes, flags, layers


@cache
def fill(pop):
    """Simple graphs with these residual degree counts on fixed vertices."""
    if not any(pop[1:]):
        return 1
    top=max(i for i,c in enumerate(pop) if c)
    counts=list(pop)
    counts[top]-=1
    result=0
    for take in product(*[range(min(c,top)+1) for c in counts[1:]]):
        if sum(take)!=top:
            continue
        rest=counts.copy()
        ways=1
        for i,k in enumerate(take,1):
            ways*=comb(counts[i],k)
            rest[i]-=k
            rest[i-1]+=k
        result+=ways*fill(tuple(rest))
    return result


@cache
def vacant(extra,pop):
    """No residual degree specified yet on extra named vertices."""
    if not extra:
        return fill(pop)
    return sum(vacant(extra-1,pop[:i]+(pop[i]+1,)+pop[i+1:]) for i in range(4))


def size(lists):
    return tuple(lists.count(i) for i in range(4))


def width2(g,w):
    """Exact width test for thresholds 0,1,2 by low-degree elimination."""
    rem={i:v.copy() for i,v in enumerate(g)}
    while rem:
        x=min(rem,key=lambda u:len(rem[u]))
        if len(rem[x])>w:
            return False
        adj=rem.pop(x)
        for u in adj:
            rem[u].remove(x)
            rem[u].update(adj-{u})
    return True


def index(g):
    edges={(i,j) for i,row in enumerate(g) for j in row if i<j}
    return next((w for w in range(3) if width2(g,w)),3),edges


def select(g):
    records={}
    for r in range(len(g)):
        a,b,c,d=layers(g,r)
        x={v for v in d if g[v]<=c}
        if x:
            records[r]=({r}|a|b|c,x)
    for i in range(len(records)+1):
        for s in combinations(records,i):
            inner=set().union(*(records[r][0] for r in s))
            yield s,inner,[records[r][1] for r in s]


def direct(g,mass,out):
    wins={r for r in range(len(g)) if flags(g,r)[0]}
    for j in range(len(wins)+1):
        for sub in combinations(wins,j):
            core=set(sub)
            for _ in range(3):
                core|=set().union(*(g[u] for u in core))
            h=[{y for y in row if x in core or y in core} for x,row in enumerate(g)]
            w,_=index(h)
            out[w,j]+=mass


def assembly(h,mass,out,log):
    w,es=index(h)
    for s,inner,options in select(h):
        if any(x not in inner and y not in inner for x,y in es):
            continue
        front=[v for v,row in enumerate(h) if v not in inner and row]
        extra=len(h)-len(front)-len(inner)
        for deg in product(*(range(4-len(h[x])) for x in front)):
            changed={v for v,k in zip(front,deg) if k}
            if any(not a-changed for a in options):
                continue
            ways=vacant(extra,size(deg))
            if not ways:
                continue
            out[w,len(s)]+=mass*ways
            log["rows"]+=1
            if len(s)>1 and changed:
                log["multiple roots and used exterior ends"]+=1
            if len(s)>1 and any(len(a)>1 for a in options):
                log["multiple roots and multiple witnesses"]+=1


def run(limit=10):
    log=Counter()
    for n,table in classes(limit):
        actual=Counter()
        predicted=Counter()
        for g,mass in table:
            direct(g,mass,actual)
            assembly(g,mass,predicted,log)
        assert actual==predicted
        def polynomial(w):
            p=[sum(predicted[i,j] for i in range(w+1)) for j in range(n+1)]
            return [sum(p[j]*comb(j,k)*(-1)**(j-k) for j in range(k,n+1))
                    for k in range(n+1)]
        hist=Counter()
        for g,mass in table:
            hist[sum(bool(flags(g,r)[0]) for r in range(n))]+=mass
        assert polynomial(3)==[hist[i] for i in range(n+1)]
        print(n,"true",polynomial(3))
        if not n%2:
            print("middle by width cutoff 0,1,2,all",[polynomial(w)[n//2] for w in range(4)])
    print("counts",dict(log),"fill states",fill.cache_info().currsize)


if __name__=="__main__":
    run()
