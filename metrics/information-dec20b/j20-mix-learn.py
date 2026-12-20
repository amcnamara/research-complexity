"""Reproducible finite checks for the separate labeled pair experiment."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
import numpy as np


def fit(n,seed):
    rng=np.random.default_rng(seed)
    x=np.array(list(product((-1,1),repeat=n)),dtype=float)
    pairs=list(combinations(range(n),2))
    v=np.column_stack([x[:,i]*x[:,j] for i,j in pairs])
    d=v.shape[1]
    def moments(a):
        p=np.exp(v@a)
        p/=p.sum()
        m=p@v
        H=v.T@(p[:,None]*v)-np.outer(m,m)
        vals=np.linalg.eigvalsh(H)
        assert vals.min()>.5 and vals.max()<1.5
        return m,H,p
    A=rng.standard_normal((n,n))
    A=A+A.T
    A/=64*np.ptp(np.linalg.eigvalsh(A))
    a=np.array([A[i,j] for i,j in pairs])
    m,H,p=moments(a)
    # Independent readings, no shared word across pairs.
    k=2**32
    raw=2*rng.binomial(k,(m+1)/2)/k-1
    e=raw-m
    b=np.zeros(d)
    for _ in range(14):
        b+=raw-moments(b)[0]
        full=np.zeros((n,n))
        for value,(i,j) in zip(b,pairs):
            full[i,j]=full[j,i]=value
        assert np.linalg.norm(full,2)<5/256
    assert np.linalg.norm(moments(b)[0]-raw)<1e-12
    linear=np.linalg.solve(H,e)
    assert np.linalg.norm(b-a-linear)<8*e@e
    q=moments(b)[2]
    osc=np.ptp(np.log(p/q))
    for i,j in combinations(range(len(q)),2):
        tv=abs(p[i]/(p[i]+p[j])-q[i]/(q[i]+q[j]))
        assert tv<=np.tanh(osc/4)+1e-14
    return len(p)*(len(p)-1)//2


def spike(n):
    x=np.array(list(product((-1,1),repeat=n)),dtype=float)
    gamma=.125
    rows=0
    for z in x[:32]:
        p=np.exp(gamma*(x@z)**2/(2*n*n))
        p/=p.sum()
        h=x.T@(p[:,None]*x)
        v=(h*np.outer(z,z))[np.triu_indices(n,1)]
        assert np.ptp(v)<1e-12
        assert 0 <= v.min() <= v.max() <= gamma/(n*(n-1)*(1-gamma/n))
        rows+=len(v)
    return rows


def anonymous():
    # One interaction, moved within the same group, exp(2 beta)=129/128.
    cells=Counter()
    alt=Counter()
    p=Counter()
    q=Counter()
    m,r=2,3
    for x in product((-1,1),repeat=2*m*r):
        u=tuple(sum(x[i:i+r]) for i in range(0,2*m*r,r))
        w=129 if x[0]==x[1] else 128
        z=129 if x[0]==x[2] else 128
        cells[u]+=w
        alt[u]+=z
        if abs(u[0]*u[2]+u[1]*u[3])<=1:
            p[x]=w
            q[x]=z
    assert cells==alt and sum(p.values())==sum(q.values())
    tv=Q(sum(abs(p[x]-q[x]) for x in p),2*sum(p.values()))
    assert tv>0
    return len(cells),len(p),tv


if __name__=="__main__":
    print("two-word tests",sum(fit(n,i) for n in (5,6,7,8) for i in range(4)))
    print("spike pair checks",sum(spike(n) for n in (8,9,10)))
    print("anonymous",anonymous())
