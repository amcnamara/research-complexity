"""Finite checks of prediction, pivots and diagonal completion."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def sampling():
    trials=0
    d=6
    R=(3,-2,0,7,4,-6)
    for x in product((0,1),repeat=d):
        t=sum(a*b for a,b in zip(R,x))
        for p in (F(1,2),F(3,4),F(7,8)):
            mean=var=0
            for bits in product((0,1),repeat=d):
                k=sum(bits)
                prob=p**k*(1-p)**(d-k)
                est=F(sum(a*b*c for a,b,c in zip(x,bits,R)))/p
                mean+=prob*est
                var+=prob*(est-t)**2
            assert mean==t
            assert var==(1-p)/p*sum((a*b)**2 for a,b in zip(x,R))
            trials+=1
    return trials


def pivots():
    n=8
    rng=np.random.default_rng(20261220)
    tests=mistakes=0
    for trial in range(10):
        M=rng.normal(size=(n,n))
        M[trial%n,:]=0
        h=rng.normal(size=n)
        # Removing any component in a fixed rank-one subspace.
        u=rng.normal(size=n)
        u/=np.linalg.norm(u)
        proj=np.eye(n)-np.outer(u,u)
        A=proj@M
        c=proj@h
        sig=np.linalg.svd(A,compute_uv=False)
        k=4
        gamma=sig[k-1]
        J=[]
        U=[]
        lengths=[]
        B=A.copy()
        for j in range(k//2):
            pivot=np.argmax((B**2).sum(axis=0))
            assert pivot not in J
            length=np.linalg.norm(B[:,pivot])
            assert length>=gamma*(k/(2*n))**.5-1e-9
            v=B[:,pivot]/length
            U.append(v)
            J.append(pivot)
            lengths.append(length)
            B-=np.outer(v,v@B)
        for word in product((0,1),repeat=n):
            x=np.array(word)
            known=x.copy()
            known[J]=0
            loss=0.
            for idx in range(len(J)-1,-1,-1):
                i=J[idx]
                s=lengths[idx]
                y=U[idx]@(A@known+c)
                assert abs(y+s*x[i]-U[idx]@(A@x+c))<1e-8
                estimate=int(abs(y+s)<abs(y))
                if estimate!=x[i]:
                    mistakes+=1
                    loss+=s**2
                known[i]=x[i]
                tests+=1
            assert loss<=4*np.linalg.norm(A@x+c)**2+1e-7
    assert mistakes>0
    return tests,mistakes


def spectra():
    n=128
    eye=np.eye(n)
    ones=np.ones((n,n))
    def large(a):
        a=a/np.linalg.norm(a,axis=1)[:,None]
        return int((np.linalg.svd(a,compute_uv=False)>.5).sum())
    assert large(eye-ones)==1
    assert large((eye-ones)-(-ones))==n
    H=np.array([[1.]])
    while H.shape[0]<n:
        H=np.block([[H,H],[H,-H]])
    H-=np.diag(np.diag(H))
    assert large(H)==n
    A=10**5*(ones-eye)+H
    assert large(A)==1
    assert large(A-10**5*ones)==n
    return "count",large(eye-ones),"positive background removed",large(A-10**5*ones)


if __name__=="__main__":
    print("sampling",sampling(),"pivots and errors",pivots(),spectra())
