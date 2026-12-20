"""Finite controls for j20-mix-physical. Integer counts and NumPy probes."""
from collections import Counter
from itertools import product
from math import gcd, log, prod, sqrt
import numpy as np


def dot(r,n):
    hist=Counter({0:1})
    t=Counter(a*b for a,b in product(range(-r,r+1),repeat=2))
    for _ in range(n):
        row=Counter()
        for x,k in hist.items():
            for y,l in t.items():
                row[x+y]+=k*l
        hist=row
    assert sum(hist.values())==(2*r+1)**(2*n)
    return hist


def boxes():
    rows=[]
    for r in (2,4,8,16):
        two=dot(r,2)
        four=dot(r,4)
        s=(2*r+1)
        assert four[0]==sum(x*x for x in two.values())
        # Check the primitive pivot bound ignoring remaining 0-determinant rows.
        for t,c in two.items():
            div=sum(1/d for d in range(1,r+1) if t%d==0)
            assert c<=s*s*(1+20*div)
        rows.append((r,round(two[0]/(s*s*log(s)),4),round(four[0]/s**6,4)))
    return rows


def phases():
    rng=np.random.default_rng(6)
    tests=0
    for r in (4,8,15,24):
        for _ in range(10):
            g=rng.uniform(-.6,.6,(2,r))
            sums=[]
            for ell in range(2):
                b=np.array([1.0])
                for a in g[ell]:
                    b=np.convolve(b,[(1-np.tanh(a))/2,(1+np.tanh(a))/2])
                sums.append(b)
            idx=np.arange(-r,r+1,2)
            z=np.outer(idx,idx).ravel()
            p=np.outer(*sums).ravel()
            h=np.bincount(z+r*r,weights=p,minlength=2*r*r+1)
            # Fourier fourth moment = collision count of two independent sums.
            size=8*r*r+1
            phi=np.abs(np.fft.fft(h,n=size))
            conv=np.convolve(h,h)
            assert abs(np.mean(phi**4)-conv@conv)<1e-12
            t=np.arange(size)*2*np.pi/size
            dist=abs(t-np.round(t/(np.pi/2))*np.pi/2)
            assert np.all(phi<=np.exp(-.01*np.minimum(1,(r*dist)**2))+1e-12)
            tests+=size
    return tests


def contrast(m,r):
    n=2*m*r
    counter=Counter()
    for x in product((-1,1),repeat=n):
        a=[sum(x[j:j+r]) for j in range(0,n,r)]
        if abs(sum(b*c for b,c in zip(a,a[m:])))>1:
            continue
        s=tuple((x[j+k]-x[j+k+1])//2
                for j in range(0,n,r) for k in range(0,r-1,2))
        counter[s]+=1
    assert all(counter[s]==counter[tuple(abs(x) for x in s)] for s in counter)
    return len(counter),sum(counter.values())


def covariance():
    rng=np.random.default_rng(629)
    rows=0
    for m,r in ((1,4),(2,2),(3,2),(2,3),(4,1)):
        n=2*m*r
        x=np.array(list(product((-1,1),repeat=n)))
        v=np.column_stack([x[:,i]*x[:,j] for i in range(n) for j in range(i)])
        a=x.reshape(len(x),2,m,r).sum(axis=-1)
        vals=np.abs((a[:,0]*a[:,1]).sum(axis=1))
        for _ in range(4):
            score=v@rng.normal(size=v.shape[1])/(1024*n)
            for w in range(1,int(r*sqrt(m))+1):
                p=np.exp(score)*(vals<=w)
                p/=p.sum()
                mu=p@v
                h=v.T@(v*p[:,None])-np.outer(mu,mu)
                assert np.linalg.eigvalsh(h).max()<5
                rows+=1
    return rows


if __name__=="__main__":
    print("lattice (r,two,four)",boxes())
    print("frequencies",phases(),"covariances",covariance())
    print("contrast", [contrast(m,r) for m,r in ((3,2),(2,3),(2,4))])
