"""Finite identities only. The probability and asymptotic bounds are analytic."""
from itertools import product
from math import asin, sqrt, pi, erf
from fractions import Fraction as F
import numpy as np

K=np.array([[1.]])
total=0
frames=0
for n in (2,4,8):
    K=np.block([[K,K],[K,-K]])
    I=np.eye(n)
    V=K/sqrt(n)
    s=1/np.sqrt(np.arange(1,n+1))
    s/=np.linalg.norm(s)
    X=np.array(list(product((-1.,1.),repeat=n)))
    for U,W in ((I,I),(V,V),(V,I),(V,V[:,::-1])):
        T=X@((U*s)@W.T)@X.T
        assert abs(np.mean(T*T)-1)<1e-12
        for j in range(1,n):
            for sel in (slice(0,j),slice(j,n)):
                t=s[sel]
                mass=t@t
                A=(U[:,sel]*t)@W[:,sel].T/sqrt(mass)
                Y=X@A@X.T
                assert abs(np.mean(Y*T)-sqrt(mass))<1e-12
                assert abs(np.mean(Y**2)-1)<1e-12
                if sel.start==j:
                    rank=1/np.linalg.norm(A,2)**2
                    assert abs(rank-(j+1)*sum(1/i for i in range(j+1,n+1)))<1e-12
                E,F0=np.abs(T)<=1,np.abs(Y)<=1
                p,q=int(E.sum()),int(F0.sum())
                if min(p,q)>0:
                    tv=abs(E/p-F0/q).sum()/2
                    assert abs(tv-1+(E&F0).sum()/max(p,q))<1e-12
                frames+=1
                total+=Y.size
noise=F(1,4000)
assert 10**4*(2*noise**2+noise**4)+F(1,50)<F(22,1000)
assert F(6,100)+F(4,100)+F(1,64)<F(1,8)<1-F(3,4)-F(6,100)
p=erf(1/sqrt(2))
assert asin(.1)/(pi*p)<.06
assert 1-sqrt(erf(1))<.125
print("comparisons",frames,"word cases",total,"angular bound",asin(.1)/(pi*p))
