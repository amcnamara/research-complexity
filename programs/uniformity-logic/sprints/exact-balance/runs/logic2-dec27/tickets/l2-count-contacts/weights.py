"""Adverse signed masses and independent labelled port counts for the cut graph."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, factorial, prod
from records import graph, paired, quotient, score, strip
from projection import links, vertices


def signed(g, expect, circuit):
    live = len(g)
    winners = {r for r in range(live) if score(g,r)[0]}
    pad = live-2*len(winners)
    g = g+[set() for _ in range(pad)]
    assert 2*sum(score(g,r)[0] for r in range(len(g)))==len(g)
    assert len(quotient(g)[0])==len(g)
    tags=list(links(g))
    touched = [vertices(t) for t in tags]
    starts = [set(t[:2]) for t in tags]
    assert set.union(*starts)==winners
    if circuit:
        order = [next(i for i,s in enumerate(starts) if s=={4*k,4*((k+1)%len(tags))})
                 for k in range(len(tags))]
    delta={}
    bins=Counter()
    anchored, unanchored = 0,0
    for mask in range(1<<len(tags)):
        I={i for i in range(len(tags)) if mask>>i&1}
        # Half is attained precisely when every potential winning pole is covered.
        f=int(set().union(*(starts[i] for i in I))==winners)
        diff,count=0,0
        part=mask
        while True:
            L=[i for i in I if part>>i&1]
            v=set().union(*(touched[i] for i in L))
            count+=int(len(v)==8*len(L) and all(v&touched[i] for i in I))
            diff+=(-1)**(len(I)-len(L))*int(set().union(*(starts[i] for i in L))==winners)
            if not part:
                break
            part=(part-1)&mask
        delta[mask]=diff
        assert f==sum(a for k,a in delta.items() if k & mask == k)
        bins[count]+=diff
        if circuit:
            # Homogeneous oriented transitions with and without a break at an anchor.
            def solutions(break_here):
                ways=0
                for first in (False,True):
                    previous=first
                    for i in order:
                        previous = i in I and not previous
                    ways+=int((not first) if break_here else previous==first)
                return ways
            anchored+=diff*solutions(True)
            unanchored+=diff*solutions(False)
        else:
            # Unique order by types gives one greedy choice for all subsets.
            selected = set()
            for i in sorted(I):
                if selected.isdisjoint(touched[i]):
                    selected |= touched[i]
            assert all(selected&touched[i] for i in I)
            anchored+=diff
    wrong=sum(k*v for k,v in bins.items())
    assert wrong==expect and anchored==sum(delta.values())==1
    print('live, isolates',live,pad,'signed bins',{k:v for k,v in bins.items() if v},
          'uncorrected',wrong,'anchor break',anchored,'cyclic recurrence',unanchored if circuit else '-')


# Vertex types have required port counts 0,1,1,2,2.
degree=(0,1,1,2,2)
zero=(0,)*len(degree)


def compatible(i,p,j,q,mode):
    return not mode or (i+2*p+j+2*q)%3!=1


def add(a,i):
    return a[:i]+(a[i]+1,)+a[i+1:]


def components(limit,mode):
    """Count ordered type sequences by first and last port data before assigning labels."""
    counts=Counter()
    counts[add(zero,0)]=1
    for ring in (False, True):
        table=Counter()
        for i in range(1,5):
            if degree[i]==1+ring:
                for q in range(degree[i]):
                    table[add(zero,i),i,1-q if ring else -1,i,q]+=1
        raw=Counter()
        for length in range(2,limit+1):
            nxt=Counter()
            for (a,start,close,i,p),weight in table.items():
                for j in range(1,5):
                    for q in range(degree[j]):
                        if not compatible(i,p,j,q,mode):
                            continue
                        b=add(a,j)
                        if degree[j]==1:
                            if not ring:
                                raw[b]+=weight
                            continue
                        nxt[b,start,close,j,1-q]+=weight
                        if ring and length>=7 and compatible(j,1-q,start,close,mode):
                            raw[b]+=weight
            table=nxt
        for a,w in raw.items():
            amount,rem=divmod(w*prod(map(factorial,a)),2*sum(a) if ring else 2)
            assert not rem
            counts[a]+=amount
    return counts


def pair_dp(c):
    @cache
    def calc(m):
        if not any(m):
            return 1
        i=next(j for j,x in enumerate(m) if x)
        amount=0
        for a,w in c.items():
            if a[i] and all(x<=y for x,y in zip(a,m)):
                ways=prod(comb(y-(j==i),x-(j==i)) for j,(x,y) in enumerate(zip(a,m)))
                amount+=w*ways*calc(tuple(y-x for x,y in zip(a,m)))
        return amount
    return calc


def direct(m, mode):
    """All matchings of actual ports, discarding defects and circuits of length below seven."""
    colors=[i for i,k in enumerate(m) for _ in range(k)]
    slots=[(v,p) for v,i in enumerate(colors) for p in range(degree[i])]
    adj=[set() for _ in colors]

    def join(spare):
        if not spare:
            return 1
        a,p = spare[0]
        avoid={a}
        for _ in range(5):
            avoid |= set().union(*(adj[v] for v in avoid))
        total=0
        for k,(b,q) in enumerate(spare[1:],1):
            if b in avoid or not compatible(colors[a],p,colors[b],q,mode):
                continue
            adj[a].add(b)
            adj[b].add(a)
            total+=join(spare[1:k]+spare[k+1:])
            adj[b].remove(a)
            adj[a].remove(b)
        return total
    return join(slots)


if __name__=='__main__':
    for t in (7,8,9):
        signed(strip(t,True),0,True)
    signed(paired(0,graph(4,combinations(range(4),2))),4,False)
    signed(paired(0,graph(6,product(range(3),range(3,6)))),2,False)
    cases=0
    for mode in (0,1):
        dp=pair_dp(components(8,mode))
        for m in product(range(7),repeat=5):
            if sum(m)<=6:
                assert direct(m,mode)==dp(m)
                cases+=1
        for m in [(0,0,0,4,3),(0,0,0,7,0),(0,1,1,3,2)]:
            assert direct(m,mode)==dp(m)
            cases+=1
        if not mode:
            assert dp((0,0,0,4,4))==2**8*factorial(7)//2
    print('auxiliary graph tests', cases, 'plus all-circuit formula on eight vertices')
