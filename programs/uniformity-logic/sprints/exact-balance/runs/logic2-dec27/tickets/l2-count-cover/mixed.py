"""Finite mixed-colour assembly and direct per-vertex comparison through eight."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations, product
from math import factorial

from cover import N, connected, names, orders, partitions, pieces, region, votes
from coefficients import region as earlier

# A triple counts choices of 6 only, 8c only and both at one vertex.
ZERO = (0,0,0)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def unit(mask):
    return tuple(int(j==mask) for j in (1,2,3))


def data(g,s,degrees):
    both = []
    for r in range(s):
        a = earlier(g,r,degrees,s)
        b = region(g,r)
        both.append((a[0] if a else None,b[0] if b and max(b[0])<s else None))
    return both


def options(bit):
    return [0]+[mask for mask in (1,2,3) if mask&bit==mask]


def coverage(g,s,degrees):
    answers = data(g,s,degrees)
    masks = [int(bool(a))+2*int(bool(b)) for a,b in answers]
    if len(set().union(*(core for pair in answers for core in pair if core)))<s:
        return Counter()
    result=Counter()
    for sub in product(*map(options,masks)):
        groups=pieces(core for choice,pair in zip(sub,answers)
                      for i,core in enumerate(pair) if choice & (1<<i))
        if len(groups)==1 and len(groups[0])==s:
            result[tuple(sub.count(j) for j in (1,2,3))]+=1
    return result


def word(values):
    return tuple(values.index(v) for v in values)


def signature(near,far,targets,deg,requests):
    # Each port sees two partitions and the degree sent and requested
    # at each numbered exit. Bare singletons do not request a degree.
    ports=[]
    for t in names(targets):
        idx=[j for j,v in enumerate(targets) if v==t]
        ports.append((word([near[i] for i in idx]),word([far[i] for i in idx]),
                      tuple(deg[near[i]] for i in idx),tuple(requests[far[i]] for i in idx)))
    return tuple(sorted(ports))


def weighted_inner(s,classes,table):
    if s==2:
        return
    for g,mass in classes:
        if not connected(g):
            continue
        free = [i for i in range(s) if len(g[i])<3]
        for q in range(4):
            weight = Fraction(mass,factorial(s)*factorial(q))
            for near in product(free,repeat=q):
                deg = [len(g[x])+near.count(x) for x in range(s)]
                if max(deg)>3:
                    continue
                for far in partitions(q):
                    if len(set(zip(near,far)))!=q or len(set(far))+s>N:
                        continue
                    h = [row.copy() for row in g]+[set() for _ in names(far)]
                    for u,v in zip(near,far):
                        h[u].add(v+s)
                        h[v+s].add(u)
                    for rq in product(*[range(far.count(j),4) if s>1 else [0] for j in names(far)]):
                        counts=coverage(h,s,deg+list(rq)) if s>1 else {ZERO:1}
                        if not counts:
                            continue
                        for together in partitions(len(set(far))):
                            sig=signature(near,far,[together[y] for y in far],deg,rq)
                            for j,ways in counts.items():
                                table[s,j,sig]+=ways*weight


@cache
def bijections(port,other):
    a,b,i,j=port
    c,d,k,l=other
    if len(a)!=len(c):
        return 0
    return sum(word([c[y] for y in p])==b and word([d[y] for y in p])==a
               and all(l[y] in (0,i[x]) and j[x] in (0,k[y]) for x,y in enumerate(p))
               for p in permutations(range(len(a))))


@cache
def match(state):
    if not state:
        return 1
    # One particular source, distinct target vertices and ports.
    source=state[-1]
    if len(source)>=len(state):
        return 0
    rest=list(state[:-1])
    def rec(i,used):
        if i==len(source):
            return match(tuple(sorted(t for t in rest if t)))
        value=0
        for v,ls in enumerate(rest):
            if v in used:
                continue
            for j,p in enumerate(ls):
                if (ways:=bijections(source[i],p)):
                    rest[v]=ls[:j]+ls[j+1:]
                    value+=ways*rec(i+1,used|{v})
                    rest[v]=ls
        return value
    return rec(0,set())


def joined(table):
    terms=sorted(table.items())
    output=Counter()
    def extend(start,s,j,ports,weight,copies):
        if s and (m:=match(tuple(sorted(p for p in ports if p)))):
            output[s,j]+=factorial(s)*weight*m
        for i in range(start,len(terms)):
            (size,k,ls),factor=terms[i]
            if s+size>N:
                break
            c=copies+1 if i==start else 1
            extend(i,s+size,add(j,k),ports+(ls,),weight*factor/c,c)
    extend(0,0,ZERO,(),Fraction(1),0)
    return output


def transform(index,invert):
    # Inverse on the subset lattice of two flags, applied to each mark.
    row=Counter({ZERO:1})
    for mask,count in enumerate(index,1):
        for _ in range(count):
            new=Counter()
            for a,v in row.items():
                for b in options(mask):
                    sign=(-1)**((mask^b).bit_count()) if invert else 1
                    new[add(a,unit(b))]+=v*sign
            row=new
    return row


def run():
    expected,table=Counter(),Counter()
    for n,classes in orders():
        for g,c in classes:
            m=[int(votes(g,r)[0])+2*int(votes(g,r)[2]) for r in range(n)]
            expected[n,tuple(m.count(j) for j in (1,2,3))]+=c
        weighted_inner(n,classes,table)
    print("aggregate terms",len(table))
    selected=joined(table)
    direct,actual=Counter(),Counter()
    for (n,j),val in expected.items():
        for k,count in transform(j,False).items():
            direct[n,k]+=count*val
    assert direct==selected
    for (n,j),val in selected.items():
        for k,count in transform(j,True).items():
            actual[n,k]+=count*val
    assert actual==expected
    print("matching states",match.cache_info().currsize)
    for n in range(1,N+1):
        both=Counter()
        for (size,(a,b,c)),val in actual.items():
            if size==n and val and 2*(a+c)==2*(b+c)==n:
                both[c]+=int(val)
        print(n,"nonzero rows",sum(size==n for size,_ in expected),
              "both middle by intersection",dict(sorted(both.items())))


if __name__=="__main__":
    run()
