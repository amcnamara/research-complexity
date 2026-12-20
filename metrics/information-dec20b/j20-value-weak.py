"""Exact finite tests for the weak-bias argument. No external libraries."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def derivatives():
    # Tuple entries are scores of the rows. Include nonsign scores.
    events=0
    for scores,h in [((-1,1),3),((-1,0,1),2)]:
        X=list(product(map(F,scores),repeat=h))
        for s in (F(0),F(1,9), F(1,3)):
            table=[]
            for x in X:
                def rest(I):
                    return prod(1+s*t for j,t in enumerate(x) if j not in I)
                r=[rest(()),sum(rest((i,))*u for i,u in enumerate(x)),
                   sum(rest((i,j))*u*v for i,u in enumerate(x)
                       for j,v in enumerate(x) if i!=j)]
                z=m=b=c=F(0)
                for R in product((0,1),repeat=h):
                    mass=prod(s*(1+t) if flag else 1-s for flag,t in zip(R,x))
                    V=sum(t for t,flag in zip(x,R) if not flag)
                    z+=mass
                    m+=mass*V
                    b+=mass*V**2
                    c+=mass*sum(t*t for t,flag in zip(x,R) if not flag)
                table.append(r+[z,m,b,c])
            for mask in range(1,2**len(X)):
                rows=[row for j,row in enumerate(table) if mask>>j&1]
                Z,A,B,z,m,b,c=map(sum,zip(*rows))
                assert Z==z and (1-s)*A==m and (1-s)**2*B==b-c
                assert (1-s)**2*(Z*B-A*A)==z*b-m*m-z*c
                events+=1
    return events


def peel(C,h,k,T):
    # Greedy maximal violating subset with *uniform* base coordinates.
    pool=set(C)
    pieces=0
    while pool:
        I=()
        block=pool.copy()
        for s in range(h,0,-1):
            for A in combinations(range(h),s):
                counts=Counter(tuple(x[i] for i in A) for x in pool)
                y,num=counts.most_common(1)[0]
                if num*k**s>T**s*len(pool):
                    I=A
                    block={x for x in pool if tuple(x[i] for i in A)==y}
                    break
            if I:
                break
        assert T**len(I)*len(pool)<=k**h
        for j in range(1,h-len(I)+1):
            for B in combinations(sorted(set(range(h))-set(I)),j):
                counts=Counter(tuple(x[i] for i in B) for x in block)
                assert max(counts.values())*k**j<=T**j*len(block)
        pool-=block
        pieces+=1
    return pieces


def partition():
    X=list(product(range(3),repeat=2))
    return sum(peel([x for j,x in enumerate(X) if mask>>j&1],2,3,F(3,2))
               for mask in range(1,2**len(X)))


def first_exit():
    # One node, two events, inverse-size prior and exact Cauchy arithmetic.
    count=0
    for vals in product(range(1,5),repeat=4):
        for a,b in product(range(1,5),repeat=2):
            q=[F(a,a+b),F(b,a+b)]
            probs=[[F(vals[i],vals[i]+vals[i+1]),F(vals[i+1],vals[i]+vals[i+1])]
                   for i in (0,2)]
            for choice in product((0,1),repeat=2):
                # One selected parameter per node. Each summand is square
                # rooted through its square so this needs no floating point.
                p=[probs[i][j] for j,i in enumerate(choice)]
                assert sum(p)**2<=sum(u*u/v for u,v in zip(p,q))*sum(q)
                count+=1
    return count


if __name__=="__main__":
    print("flags",derivatives())
    print("pieces",partition())
    print("prefix Cauchy",first_exit())
