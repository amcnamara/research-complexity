"""Exact leaf, adaptive-path and Gram tests for one batch per observer."""
from fractions import Fraction as F
from itertools import product


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def gram(h):
    rows=list(product((0,1),repeat=4))
    def sign(row,j):
        a,b,c,d=row
        return (-1)**(a*(d if j else c)+b*(c if j else d))
    n=len(rows)
    ratios=[[1+(sign(row,j)-F(1,4))/2 for row in rows] for j in range(2)]
    gram=[[abs((dot(r,s)/n)**h-1) for s in ratios] for r in ratios]
    cap=max(map(sum,gram))/2
    samples=list(product(range(n),repeat=h))
    def mass(x,r):
        v=F(1)
        for j in x:
            v*=r[j]
        return v/len(samples)
    laws=[[mass(x,r) for x in samples] for r in ratios]
    assert all(sum(p)==1 for p in laws)
    cases=0
    for i,j in product(range(4),repeat=2):
        for a,b in product(range(2),repeat=2):
            t=[int(rows[x[0]][i]==a and rows[x[-1]][j]==b) for x in samples]
            q=F(sum(t),len(t))
            assert sum((dot(p,t)-q)**2 for p in laws)/2<=cap*q*(1-q)
            cases+=1
    return cases


def interleaving():
    ref=[F(1,2),F(1,4),F(1,8),F(1,8)]
    laws=[[F(3,8),F(1,8),F(2,8),F(2,8)],
          [F(1,8),F(3,8),F(3,8),F(1,8)]]
    cases=0
    for a,b,c in product(range(4),repeat=3):
        def path(i,j):
            x=(i==a)
            y=(j==(b+x)%4)
            z=(i==(c+y)%4)
            return x,y,z
        def transcript(p,r):
            d={}
            for i,j in product(range(4),repeat=2):
                t=path(i,j)
                d[t]=d.get(t,0)+p[i]*r[j]
            return d
        def tv(p,r):
            return sum(abs(p[t]-r[t]) for t in p)/2
        q=transcript(ref,ref)
        for p in laws:
            obs=tv(q,transcript(p,p))
            lhs=tv(q,transcript(p,ref))
            rhs=tv(q,transcript(ref,p))
            assert obs<=lhs+rhs
            for other in range(4):
                leaves={path(i,other) for i in range(4)}
                assert len(leaves)<=4
                marg=[sum(ref[i] for i in range(4) if path(i,other)==t)
                      for t in leaves]
                assert sum(marg)==1
            cases+=1
    return cases


if __name__=="__main__":
    print("Gram",sum(gram(h) for h in (1,2)))
    print("interleaving",interleaving())
