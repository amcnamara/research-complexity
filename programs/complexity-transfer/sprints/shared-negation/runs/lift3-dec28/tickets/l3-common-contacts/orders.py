"""Exhaust all families on four bits. Bits are numbered in reading order."""
from collections import Counter
from itertools import combinations,permutations

n=4
vertices=range(n)
pairs=list(combinations(vertices,2))
# The leftmost bit is the highest power of two.
bit=[1<<(n-i-1) for i in vertices]
stats=Counter()
N=1<<n


def matching(edges):
    return int(bool(edges))+int(any(len({i,j,a,b})==4
                                     for (i,j),(a,b) in combinations(edges,2)))


def exchange(x,y,i,j):
    gains=y & ~x
    return bool(x & ~y & bit[j]) and (gains & ~(2*bit[j]-1)) == bit[i]


def check():
    witnesses={(i,j):[(1<<x)|(1<<y) for x in range(N) for y in range(x+1,N)
                         if exchange(x,y,i,j)] for i,j in pairs}
    alt={}
    for x in range(N):
        for i in vertices:
            z=x & ~bit[i]
            alt[x,i]=sum(1<<y for y in range(N) if not y&bit[i]
                         and z&y==z and y//bit[i]==z//bit[i])
    for mask in range(1,1<<N):
        missing=[p for p in pairs if not any(mask&w==w for w in witnesses[p])]
        r=matching(missing)
        assert mask.bit_count()*(r+1)<=10*N
        seen=set()
        for x in range(N):
            if not mask>>x&1:
                continue
            for i,j in missing:
                if x&bit[i] and x&bit[j]:
                    assert not mask&alt[x,i] or not mask&alt[x,j]
                    stats['double hits']+=1
            # Stronger injectivity, over all safe erasures.
            for t in vertices:
                if x&bit[t] and not mask&alt[x,t]:
                    u=x^bit[t]
                    assert not mask>>u&1 and u not in seen
                    seen.add(u)
                    stats['safe']+=1
        stats['families']+=1


def reorder():
    # Relative order of R is fixed, arbitrary placements of dropped gates.
    for mask in range(1<<n):
        R=[t for t in vertices if mask&bit[t]]
        for p in permutations(vertices):
            if [t for t in p if t in R]!=R:
                continue
            for x,y in combinations(range(N),2):
                u,v=(sum(bit[i] for i,t in enumerate(p) if z&bit[t]) for z in (x,y))
                for i,j in combinations(R,2):
                    if exchange(x,y,i,j):
                        if not (x^y)&~mask:
                            assert exchange(u,v,p.index(i),p.index(j))
                            stats['reordered']+=1
                        elif u<v and not exchange(u,v,p.index(i),p.index(j)):
                            stats['free outside gain']+=1


if __name__=='__main__':
    check()
    reorder()
    print(dict(stats))
    assert stats['free outside gain']>0
