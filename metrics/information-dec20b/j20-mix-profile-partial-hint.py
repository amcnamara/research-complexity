"""Rational two-batch fit, using the earlier frame and rational Jacobi code.
Python 3.13 + NumPy. All learning arithmetic is rational.
The diagnostics are deterministic and do not measure sample complexity.
"""
from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
from itertools import product
import numpy as np

def load(name,path):
    spec=spec_from_file_location(name,path)
    mod=module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

here=Path(__file__).resolve().parent
frame=load("frame",here/"j20-mix-profile-frame-training.py")
pca=load("pca",here.parent/"information-dec20"/"i20-synth-pca.py")
L=10**6
delta=F(1,10**5)


def update(Q,words,limit=L):
    """Given the rational unit seed, use independent full observations."""
    n=len(Q)
    Q=np.array(Q,dtype=object)
    acc=np.zeros((n,n),dtype=object)
    count=0
    for x,y in words:
        assert len(x)==len(y)==n and all(a in (-1,1) for a in (*x,*y))
        x=np.array(list(map(int,x)),dtype=object)
        y=np.array(list(map(int,y)),dtype=object)
        t=x@Q@y
        value=max(-limit,min(limit,t))
        acc+=np.outer(x,y)*value
        count+=1
    assert count>0
    return Q-acc*F(1,count)


def truncate(Y,r):
    """Polynomial precision without separating equal eigenvalues."""
    n=len(Y)
    Y=np.array([list(map(F,row)) for row in Y],dtype=object)
    assert Y.shape==(n,n) and 1<=r<=n
    Q,D,_=pca.jacobi(Y@Y.T,delta**2/r)
    W=Q[:,sorted(range(n),key=lambda i:-D[i])[:r]]
    C=W.T@Y
    if not any(C.flat):
        C[0,0]=F(1)
    U=np.array(frame.sphere(list(C.flat)),dtype=object).reshape(C.shape)
    A=W@U
    assert sum(v*v for v in A.flat)==1
    return A.tolist()


def fit(V,batch1,batch2):
    seed=frame.fit(V,batch1)
    return truncate(update(seed,batch2),len(V[0]))


def checks():
    from random import Random
    from math import sqrt, comb, exp, fsum
    Code=frame.deployment.Code
    # The first three right axes are given, the fourth replaced by a null axis.
    V=np.eye(5,dtype=object)[:,[0,1,2,4]].tolist()
    def data():
        for signs in product((-1,1),repeat=10):
            x,y=signs[:5],signs[5:]
            s=abs(frame.dot(x[:4],y[:4]))
            for _ in range({0:7,2:4,4:1}[s]):
                yield x,y
    A=fit(V,data(),data())
    corr=abs(sum(A[i][i] for i in range(4)))/2
    assert corr>F(9,10) and abs(A[3][3])>F(1,3)
    label=Code(A,F(1,40)).address(Random(21).getrandbits)
    word=Code(A,F(1,40)).decode(label,Random(12).getrandbits)
    assert label!="0" and len(word)==10
    print("constructed transcripts",sum(1 for _ in data()),"correlation",float(corr))
    # Force a clipped large conditional coefficient of each sign.
    Q=[[F(1,2) if i==j else F(0) for i in range(4)] for j in range(4)]
    for s in (-1,1):
        y=update(Q,[([1]*4,[s]*4)],1)
        assert all(v==-1 for v in (y-Q).flat)
    # Exact quarter-energy hints. For diagonal A the matched signs are
    # exchangeable, so their off-diagonal moment follows from S^2.
    for b in range(2,18):
        k=b*b
        r=4*k
        w=[(2*i-r,comb(r,i)/2**r*exp(-(2*i-r)**2/(2*r))) for i in range(r+1)]
        var=fsum(s*s*p for s,p in w)/fsum(p for _,p in w)
        rho=(var-r)/(r*(r-1))
        inside=-(k-1)*rho/b
        outside=-k*rho/b
        gap=sqrt(k*(inside-.25/sqrt(r))**2+(r-k)*(outside-.25/sqrt(r))**2)
        assert 0<gap<1/k
    print("quarter energy",16,"last r",r,"population update error",gap)
    # F-bias confined to one missing singular direction, simultaneous
    # spectral noise on the rest. Ties straddle the chosen rank in controls.
    count=0
    for n in range(2,9):
        for r in range(1,n):
            W=np.eye(n,dtype=object)
            W[0,0]=W[-1,-1]=F(3,5)
            W[-1,0]=F(4,5)
            W[0,-1]=F(-4,5)
            for kind in ("zero","tie","spike"):
                vals=[F(kind=="tie")]*n
                if kind=="spike":
                    vals=[F(i<r)+delta/n+delta*(i==0) for i in range(n)]
                out=truncate(W@np.diag(vals),r)
                assert len(frame.deployment.frame(out)[0])<=r
                if kind=="spike":
                    corr=abs(sum(W[i,j]*out[i][j] for j in range(r) for i in range(n)))/sqrt(r)
                    assert corr>.99999
                count+=1
    print("rational projections",count)


if __name__=="__main__":
    checks()
