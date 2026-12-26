"""Finite checks of the incidence comparisons and adaptive block exposures."""
from fractions import Fraction as F
from math import comb, prod
from itertools import combinations, product
from collections import Counter

def ratio(v,k,d):
    return F(comb(v-d-2,k-2),comb(v-3,k-2)+comb(v-d-3,k-3))

def ratios():
    direct=bounded=0
    for v in range(9,16):
        for d in range(min(v//2-1,6)):
            allowed = [frozenset(X) for X in combinations(range(v),(v+1)//2)
                       if 0 not in X or set(X).isdisjoint(range(1,d+1))]
            both = lambda i,j:sum(i in X and j in X for X in allowed)
            assert F(both(0,v-1),both(v-1,v-2))==ratio(v,(v+1)//2,d)
            direct+=1
    for V in (4096,4097,6144,8193,12288,16385):
        limit=V//2048
        # Include intentionally loose boundary classes.
        for fixed in range(2*limit+1):
            v=V-fixed
            for selected in range(fixed+1):
                k=(V+1)//2-selected
                for d in range(1,limit+1):
                    p=[F(k-2,v-3-i) for i in range(d)]
                    assert min(p)>=F(498,1000) and max(p)<=F(502,1000)
                    inv=prod(1/(1-x) for x in p[:-1])+p[-1]
                    assert inv>1 and (inv<=16)==(d<=4)
                    if fixed in (0,1):
                        assert inv*ratio(v,k,d)==1
                    bounded+=1
    print("direct clique counts and conditional boundaries",direct,bounded)

def local(v,edges,required):
    # All constraints are inside the first eight points. Count completions by weight.
    k=(v+1)//2
    total=0
    for values in product((0,1),repeat=8):
        if any(not values[i] for i in required):
            continue
        if any(values[i] and values[j] for i,j in edges):
            continue
        total+=comb(v-8,k-sum(values))
    return total

def escape():
    # One outside negative link makes the next star probe admissible.
    v=16384
    edges=[(0,i) for i in range(1,6)]
    maximum=local(v,edges,[6,7])
    assert 16*local(v,edges,[0,7]) < maximum
    assert 16*local(v,edges,[5,6]) >= maximum
    # Use a ninth free point by comparing with a conditional count on the same eight.
    edges.append((5,6))
    hits=local(v,edges,[0,7])
    available=0
    for bits in product((0,1),repeat=7):
        if any(bits[i] and bits[j] for i,j in edges):
            continue
        available+=comb(v-9,(v+1)//2-2-sum(bits))
    assert 16*hits>=available
    print("admissibility before and after an outside miss",
          round(float(16*ratio(v,(v+1)//2,5)),6),
          round(float(F(16*hits,available)),6))

def exchange():
    # Conditional inclusion and the disjoint swap in (22), with a large pool
    # of free positions represented by binomial weights.
    v,k=20480,10240
    weight=[comb(v-5,k-j) for j in range(6)]
    states=list(product((0,1),repeat=5))
    cases=0
    for mask in range(1<<10):
        edges=[(u,w) for j,(u,w) in enumerate(combinations(range(5),2)) if mask>>j&1]
        valid=[x for x in states if not any(x[i] and x[j] for i,j in edges)]
        mass = {x:weight[sum(x)] for x in valid}
        S=[j for i,j in edges if i==0]
        if not S:
            continue
        c=sum(mass[x] for x in valid if x[0])
        seen=set()
        for i in S:
            neigh={a+b-i for a,b in edges if i in (a,b)}-{0}
            chosen=[x for x in valid if x[0] and not any(x[j] for j in neigh)]
            assert sum(mass[x] for x in chosen) >= F(49,100)**len(neigh)*c
            for x in chosen:
                y=list(x)
                y[0],y[i]=0,1
                y=tuple(y)
                assert y not in seen and mass[y]==mass[x]
                seen.add(y)
        assert sum(mass[x] for x in seen)<=sum(mass.values())-c
        cases+=1
    print("negative graphs with swap injections",cases)
    # Outside the window, three neighbors of c are forced out and the
    # remaining vertex is an extra neighbor of one of those three.
    # Conditional on c, it is high with probability 31/60.
    assert 64//2048 < 4 and F(29,60)<F(49,100)

def blocks():
    cases=missed=0
    for j in (2,6):
        words=Counter()
        for x in product((0,1),repeat=2*j):
            rem=[list(range(j)),list(range(j,2*j))]
            streams=[[],[]]
            h=5
            while any(rem):
                g=h%2 if rem[h%2] else 1-h%2
                if len(streams[g])==j-1 and not any(streams[g]):
                    if all(not rem[i] or
                           (len(streams[i])==j-1 and not any(streams[i])) for i in range(2)):
                        break
                    g=1-g
                i=rem[g].pop(h%len(rem[g]))
                streams[g].append(x[i])
                h=3*h+x[i]+1
            outside=sum(x[i] for group in rem for i in group)
            for g in range(2):
                streams[g].extend(x[i] for i in rem[g])
            key=tuple(streams[0]+streams[1])
            count=sum(tuple(row)==(0,)*(j-1)+(1,) for row in streams)
            assert count<=outside
            words[key]+=1
            cases+=1
            missed+=count
        assert len(words)==2**(2*j)
    print("interleaved words and forced unread positives",cases,missed)

if __name__=="__main__":
    ratios()
    escape()
    exchange()
    blocks()
