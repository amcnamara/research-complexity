"""Learn one matrix from independent sign pairs and the public right frame.
Only rational arithmetic enters the fit. The diagnostics use deliberately
constructed data and do not test the asymptotic failure probability.
"""
from fractions import Fraction as F
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
from math import isqrt
from pathlib import Path

spec=spec_from_file_location("deployment",Path(__file__).with_name("j20-mix-profile-deployment.py"))
deployment=module_from_spec(spec)
spec.loader.exec_module(deployment)
dot=deployment.dot
tol=F(1,10**6)


def negative(G):
    """For rational symmetric G return v with v^T G v < 0, or None."""
    rows=[]
    while G:
        a=G[0][0]
        b=G[0][1:]
        if a<0:
            v=[F(1)]+[F(0)]*len(b)
            break
        if not a:
            j=next((i for i in range(1,len(G)) if G[0][i]),None)
            if j is not None:
                v=[F(0)]*len(G)
                v[j]=F(1)
                v[0]=(-1-G[j][j])/(2*G[0][j])
                break
            row=b
        else:
            row=[x/a for x in b]
        rows.append(row)
        G=[[x-y*z for x,z in zip(u[1:],row)] for u,y in zip(G[1:],b)]
    else:
        return None
    for row in reversed(rows):
        v.insert(0,-dot(row,v))
    return v


def approx_min(C):
    """Positive semidefinite input, nonzero rational approximate minimizer."""
    lo=F(0)
    hi=C[0][0]+1
    best=[F(1)]+[F(0)]*(len(C)-1)
    while hi-lo>tol:
        mid=(lo+hi)/2
        G=[[v-mid*(i==j) for j,v in enumerate(u)] for i,u in enumerate(C)]
        v=negative(G)
        if v is None:
            lo=mid
        else:
            hi,best=mid,v
    return best


def sphere(v):
    """Rational unit vector within 1/2048 of ±v/||v||."""
    k=max(range(len(v)),key=lambda i:abs(v[i]))
    if v[k]<0:
        v=[-a for a in v]
    t=4096**2*dot(v,v)/(v[k]**2)
    q=(1+isqrt(t.numerator//t.denominator))*v[k]/4096
    z=[x/(q+v[k]) if i!=k else F(0) for i,x in enumerate(v)]
    s=dot(z,z)
    u=[2*a/(1+s) for a in z]
    u[k]=(1-s)/(1+s)
    assert dot(u,u)==1
    return u


def fit(V,words):
    """V has n rows and r orthonormal columns. words emits (x,y) pairs."""
    V=[list(map(F,row)) for row in V]
    cols=list(zip(*V))
    r=len(cols)
    n=len(V)
    assert 1<=r<=n and all(len(row)==r for row in V)
    assert all(dot(u,v)==(i==j) for i,u in enumerate(cols) for j,v in enumerate(cols))
    d=n*r
    C=[[F(0)]*d for _ in range(d)]
    m=0
    for x,y in words:
        assert len(x)==len(y)==n and all(a in (-1,1) for a in (*x,*y))
        t=[dot(col,y) for col in cols]
        z=[a*b for a in x for b in t]
        for i,u in enumerate(z):
            for j in range(i+1):
                C[i][j]+=u*z[j]
        m+=1
    assert m
    C=[[C[max(i,j)][min(i,j)]/m for j in range(d)] for i in range(d)]
    u=sphere(approx_min(C))
    return [[dot(u[i*r:i*r+r],v) for v in V] for i in range(n)]


def checks():
    from random import Random
    from math import sqrt
    def sq(G,v):
        return dot(v,[dot(row,v) for row in G])
    count=0
    for a,b,c in product(range(-5,6),repeat=3):
        G=[list(map(F,row)) for row in [[a,b],[b,c]]]
        v=negative(G)
        assert (v is None)==(a>=0 and c>=0 and a*c>=b*b)
        if v is not None:
            assert sq(G,v)<0
        count+=1
    print("signed pivot cases",count)
    count=0
    for n in range(1,10):
        for m in (1,3,10,100,1000):
            v=[F((-3)**i,2**(m+i)) for i in range(n)]
            for scale in (F(0),F(1),F(2**min(m,48))):
                a=dot(v,v)
                C=[[scale*((i==j)-x*y/a) for j,y in enumerate(v)] for i,x in enumerate(v)]
                w=approx_min(C)
                assert sq(C,w)<=tol*dot(w,w)
                u=sphere(w)
                assert dot(w,u)**2 >= (1-F(1,2048**2))*dot(w,w)
                count+=1
    print("minimum and normalization",count)
    # Coordinates in the supplied frame are rotated away from singular axes.
    # Exact deterministic data give weight 1 on aligned and 4 on mixed triples.
    V=[[F(3,5),F(-4,5),0],[F(4,5),F(3,5),0],[0,0,1],[0,0,0]]
    def words():
        for z in product((-1,1),repeat=8):
            x,y=z[:4],z[4:]
            for _ in range(1 if abs(dot(x[:3],y[:3]))==3 else 4):
                yield x,y
    A=fit(V,words())
    assert sum(dot(u,u) for u in A)==1
    overlap=abs(sum(A[i][i] for i in range(3)))/sqrt(3)
    assert overlap>.99999
    print("rotated frame",sum(1 for _ in words()),"words, overlap",overlap)
    # Independent bit streams exercise the original two-stage interface.
    e=F(1,40)
    enc=deployment.Code(A,e)
    label=enc.address(Random(618).getrandbits)
    assert label!="0" and len(label)<=enc.width
    out=deployment.Code(A,e).decode(label,Random(91).getrandbits)
    assert len(out)==8 and set(out)<=set((-1,1))
    print("address",len(label),"bits, output",len(out),"signs")
    # Completely uninformative transcript. The output must still be legal.
    Z=fit(V,[([1]*4,[1]*4)])
    assert sum(dot(u,u) for u in Z)==1
    assert deployment.Code(Z,e).r<=3


if __name__=="__main__":
    checks()
