"""Finite controls for alternative copies, high layer closure and isolated vertices."""
from itertools import combinations
from fractions import Fraction as F
from math import comb
from random import Random

def edges(v):
    return set(combinations(sorted(v),2))

def upper():
    cases = perms = false_outside = 0
    # At q within (8), universal q-extension of h edges tests clique membership.
    for n,k in ((5,3),(6,3),(7,4),(8,4)):
        pairs = edges(range(n))
        K = [edges(c) for c in combinations(range(n),k)]
        h = comb(k,2)
        bound = len(pairs)-comb(n-k+2,2)
        for q in {h,bound}:
            for x in combinations(pairs,h):
                s = set(x)
                if s not in K:
                    # Explicit coloring witness for a false extension.
                    classes = [[i] for i in range(n)]
                    # Merge nonadjacent color classes, searching if necessary.
                    def fill(groups):
                        if len(groups) == k-1:
                            return groups
                        for j in range(len(groups)):
                            for i in range(j):
                                if not (s & edges(groups[i]+groups[j])):
                                    new = groups[:i]+[groups[i]+groups[j]]+groups[i+1:j]+groups[j+1:]
                                    answer = fill(new)
                                    if answer:
                                        return answer
                    groups = fill(classes)
                    allowed = pairs - set().union(*(edges(c) for c in groups))
                    assert s <= allowed and len(allowed) >= q
                    # All q-extensions inside this coloring avoid k-cliques.
                cases += 1
        for a,b in combinations(pairs,2):
            hits = sum(a in c and b in c for c in K)
            j = len(set(a+b))
            assert hits == (comb(n-j,k-j) if k>=j else 0)
            perms += 1
        if k==3:
            # Use an h-edge nonclique and the
            # all-edges layer instead, where every permutation is sound.
            x = {e for e in pairs if 0 in e}
            s = set(sorted(x)[:h])
            assert s not in K and any(c <= pairs for c in K)
            false_outside += 1
    print('minterm tests, pair counts, out-of-range controls', cases,perms,false_outside)

def veto():
    # Distinct weight profiles include an arbitrary law and ties.
    rng = Random(237)
    tested = averaged = 0
    for n in (216, 260):
        order = sorted(edges(range(n)))
        N = len(order)
        k = (n+1)//2
        for l in (1,2,3):
            for mode in range(4):
                den = [rng.randrange(1,10000) for i in order]
                if mode==1:
                    den = [int(i[0]==17) for i in order]
                elif mode==2:
                    den = [1 for i in order]
                elif mode==3:
                    den = [int(i in {(2,3),(0,1)}) for i in order]
                top = sorted(range(N),key=lambda i:-den[i])[:12*l]
                isolate = set().union(*(order[i] for i in top))
                rest = sorted(set(range(n))-isolate)
                free = edges(rest)
                forced = set(order)-free
                assert all(order[i] in forced for i in top)
                total = sum(den)
                assert max(den[i] for i,e in enumerate(order) if e in free)*12*l <= total
                for w in ((N+2)//3, N//2, 2*N//3):
                    if w>len(free) or F(w,len(free))>F(7,10):
                        continue
                    positive = edges(rest[:k]) | {(rest[0],x) for x in rest[k:]}
                    positive |= set(sorted(free-positive)[:w-len(positive)])
                    assert len(positive) == w and positive.isdisjoint(forced)
                    assert {v for u in positive for v in u} == set(rest)
                    # Average over the remaining vertex permutations by orbit.
                    avg = 1-F(w,len(free))*F(sum(x for i,x in enumerate(den)
                                                    if order[i] in free),total)
                    assert avg-F(1,12) >= F(1,5)
                    tested += 1
                E = rng.sample(order,l)
                hits = [(sum(((u+j)%n in isolate or (v+j)%n in isolate)
                             for u,v in E)) for j in range(n)]
                assert F(sum(hits),n*l)<=F(48*l,n)
                averaged += 1
    print('heavy edge controls and cyclic averages',tested,averaged)

def masks():
    count = 0
    for n in range(1,10):
        for m in range(1,n+1):
            for l in range(1,m+1):
                for hits in range(m+1):
                    missing = 1-F(comb(m-hits,l),comb(m,l))
                    assert missing<=F(l*hits,m)
                    count+=1
    print('thinning bounds',count)

if __name__=='__main__':
    masks()
    upper()
    veto()
