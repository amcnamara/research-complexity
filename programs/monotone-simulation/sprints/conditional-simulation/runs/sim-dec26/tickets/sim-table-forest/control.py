"""Elementary controls for the visible-layout comparison."""
from itertools import combinations
from math import comb
from random import Random

def powers(s):
    for k in range(len(s)+1):
        yield from map(frozenset, combinations(s,k))

def scales():
    cases=0
    for i in range(16,70):
        for v in (1<<i,(1<<i)+1):
            N=comb(v,2)
            for M in (1,v//3,v-1):
                l=2*M+1
                b=N//(512*l)
                assert comb(13*v//25,2)+l<N//3
                assert (12*v//25)**2-M>=N//4
                assert l*b<=N//512<N//64
                # (3/4)^3 < 1/2. Use an integer majorant for (30).
                if i>=21:
                    assert 1+2*M+v*(l.bit_length()-b//3)<0
                cases+=1
    print("weight and bucket margins",cases)

def coding():
    rnd=Random(131)
    labels=list(range(40))
    covered=filled=0
    for _ in range(12):
        arrangements=[]
        for j in range(20):
            p=rnd.sample(labels,12)
            arrangements.append([set(p[i:i+3]) for i in (0,3,6,9)])
        for word in range(16):
            optional=set(rnd.sample(labels,23))
            mandatory=set(rnd.sample(sorted(set(labels)-optional),8))
            buckets=next(row for row in arrangements if all(b&optional for b in row))
            coded=mandatory.copy()
            for i,b in enumerate(buckets):
                if len(coded&b)%2 != (word>>i)&1:
                    coded.add(min(optional&b))
            assert mandatory<=coded<=mandatory|optional
            covered+=1
            rest=sorted(optional-set().union(*buckets))
            for target in (12,14,17,19):
                assert 0<=target-len(coded)<=len(rest)
                result=coded|set(rest[:target-len(coded)])
                assert len(result)==target
                assert sum((len(result&b)%2)<<i for i,b in enumerate(buckets))==word
                filled+=1
    print("role words and exact fills",covered,filled)

def misleading():
    # Two triangles, each needing one mandatory link and both links
    # incident with its designated leaf. All other positions are isolated
    # edges in a bipartite component. Parities may be misleading.
    gadgets=(({0},{1,2}),({3},{4,5}))
    checked=ok=blocked=0
    for Y in powers(range(10)):
        actual=({0,1,2}<=Y or {3,4,5}<=Y)
        for bucket in ({0,6,7},{3,7,8,9},{0,3,8}):
            # Role labels depend only on signs outside {1,2,4,5}.
            label=len(bucket&Y)%2
            mandatory,data=gadgets[label]
            yes=mandatory<=Y and len(data&Y)>=2
            assert not yes or actual
            checked+=1
            ok+=yes
            blocked+=int(actual and not yes)
    assert ok and blocked
    print("decoded tests, accepted, true words missed by this label",checked,ok,blocked)

if __name__=="__main__":
    scales()
    coding()
    misleading()
