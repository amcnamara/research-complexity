"""Exact first-discovery counts against adaptive membership simulation."""
from itertools import permutations, product
from math import comb, perm
from fractions import Fraction as F
from collections import defaultdict


def check(m):
    edges=list(product(range(m),repeat=3))
    schedules=0
    triples=0
    for seed in range(5):
        for h in range(1,m+1):
            positions=defaultdict(set)
            counts=defaultdict(int)
            for p,q in product(permutations(range(m)),repeat=2):
                found=[]
                known={}
                hits=[]
                for j in range(1,m**3+1):
                    fresh=[e for e in edges if e not in known]
                    if known and (seed+j)%7==0:
                        e=next(iter(known))
                    else:
                        e=fresh[(seed+3*j+sum(hits))%len(fresh)]
                    i,b,c=e
                    if e in known:
                        continue
                    known[e]=(p[i],q[i])==(b,c)
                    if known[e]:
                        found.append(e)
                        hits.append(j)
                        if len(hits)==h:
                            positions[tuple(hits)].add(tuple(found))
                            counts[tuple(hits)]+=1
                            break
                triples+=1
            assert all(len(x)==1 for x in positions.values())
            for T in range(m**3+1):
                num=sum(count for pos,count in counts.items() if pos[-1]<=T)
                assert num*perm(m,h)**2<=comb(T,h)*perm(m,m)**2
                schedules+=1
    return schedules,triples


def signs():
    tests=0
    for m in range(1,101):
        for h in range((m-1)//8+1):
            t=(11*m+15)//16
            null=F(sum(comb(m-h,j) for j in range(t-h,m-h+1)),2**(m-h))
            true=F(sum(comb(m,j)*3**j for j in range(t,m+1)),4**m)
            assert true>null
            assert t-h-F(m-h,2)>=m/8
            tests+=1
    return tests


if __name__=="__main__":
    print("cap and history checks",check(3),check(4))
    print("sign comparisons",signs())
