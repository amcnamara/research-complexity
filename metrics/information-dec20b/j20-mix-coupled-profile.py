"""Exact overlap and frame checks, numerical probe and cosine controls."""
from fractions import Fraction as F
from itertools import product
from math import exp, hypot, log, sqrt
import numpy as np

P=[tuple(F(i,4) for i in a) for a in product(range(5),repeat=3) if sum(a)==4]
def tv(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2

def filtered(a,g):
    u=[x*y for x,y in zip(a,g)]
    return sum(u),[x/sum(u) for x in u] if sum(u) else []

cases=0
for g in product((F(0),F(1,2),F(1)),repeat=3):
    for a,b in product(P,repeat=2):
        p,x=filtered(a,g)
        q,y=filtered(b,g)
        if p*q:
            assert tv(x,y)*max(p,q)<=tv(a,b)
            cases+=1

frames=probes=0
V=np.array([[1]],dtype=np.int64)
for j in range(1,9):
    V=np.block([[V,V],[V,-V]])
    n=len(V)
    for r in set((1,max(1,2*(int(sqrt(n))//2)-1),n-1)):
        A=V[:,:r]@V[:,:r].T
        B=V[:,r:]@V[:,r:].T
        assert np.all(A%2==1) and np.all(B%2==1)
        assert np.all(A@B==0) and np.all(A+B==n*np.eye(n))
        assert (A*A).sum()==n*n*r and (B*B).sum()==n*n*(n-r)
        frames+=1
        N,k=2*n,2*r
        s=k/N
        v=s+2*N/k
        for norm2 in (0,k,N):
            logsecond=k*log(v/sqrt(s*(2*v-s)))+norm2/(2*v-s)
            assert logsecond<=(k/2)*log(1+2*N/(k*s))+k/4+1e-12
            probes+=1

x=exp(-.5)
y=(1-exp(-2))**2/8
gap=(hypot(x,y)-x)/4
assert gap>.001
print("filters",cases,"frames",frames,"envelopes",probes,"gap",gap)
