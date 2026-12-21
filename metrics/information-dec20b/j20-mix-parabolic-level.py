"""Exact parabolic levels, mask fibers and ordinary-bit control."""
from collections import Counter
from itertools import combinations, product

def offsets(m):
    return [(2*m*m+1)*i+i*i for i in range(1,m+1)]

total=masks=words=0
for m in range(2,100):
    d=offsets(m)
    sums={a+b for a,b in combinations(d,2)}
    assert len(sums)==m*(m-1)//2
    total+=len(sums)
for m in range(2,11):
    edges=list(combinations(range(m),2))
    n=m+len(edges)
    C=set()
    for x in product((-1,1),repeat=m):
        z=tuple(x[i]*x[j] for i,j in edges)
        C.add(sum((1<<i) for i,u in enumerate(x+z) if u<0))
    assert len(C)==2**m
    charge=0
    for s in C:
        left=Counter(w&~s for w in C)
        right=Counter(w&s for w in C)
        if s:
            assert set(left.values())=={2} and set(right.values())=={1}
        else:
            assert len(left)==2**m and len(right)==1
        charge+=left[0]*right[0]
    assert charge==3*2**m-2
    masks+=len(C)

    if m>5:
        continue
    w=[1<<a for a in offsets(m)]
    constant=sum(a*a for a in w)
    legal=set()
    for word in range(2**n):
        u=[1-2*((word>>i)&1) for i in range(n)]
        X=sum(a*b for a,b in zip(u,w))
        Y=constant+2*sum(w[i]*w[j]*v for (i,j),v in zip(edges,u[m:]))
        if Y==X*X:
            legal.add(word)
    assert legal==C
    words+=2**n

for a,b,z in product((0,1),repeat=3):
    penalty=a*b-2*a*z-2*b*z+3*z
    assert penalty>=0 and (penalty==0)==(a*b==z)
print("exponent pairs",total,"complete words",words,"mask fibers",masks,"bit controls",8)
