"""Conditional leaf-law controls for the fixed-error causal replacement."""
from itertools import product
from math import log
import numpy as np

rng = np.random.default_rng(88524)
tol = 3e-12


def H(f):
    u=f[f>0]
    return -u@np.log(u)


def dist(a,b):
    return np.sum(abs(a-b))/2


def h2(a,b):
    return np.sum((np.sqrt(a)-np.sqrt(b))**2)


def children(f,g,rho,bmass=1.,rmass=1.):
    if len(g)==1:
        return [(bmass,rmass)]
    mid=len(g)//2
    total=f.sum(axis=1)
    trans=np.divide(f[:,:mid].sum(axis=1),total,out=np.zeros(3),where=total>0)
    b0=min(bmass,bmass*np.median(trans))
    # Current prefix only, independent of policies below the two children.
    r0=min(rmass,max(0.,(1+rho)*g[:mid].sum()-rho*b0))
    return (children(f[:,:mid],g[:mid],rho,b0,r0)+
            children(f[:,mid:],g[mid:],rho,bmass-b0,rmass-r0))


def replace(f,rho,k):
    new=np.zeros((7,2**k))
    new[3:6]=f
    for x in range(3):
        pair=np.delete(f,x,axis=0)
        g=pair.mean(axis=0)
        b,r=np.array(children(f,g,rho)).T
        if x:
            assert np.max(abs(new[6]-b))<tol
        new[x],new[6]=r,b
        t=(r+rho*b)/(1+rho)
        avg=sum(map(H,pair))/2
        D=H(g)-avg
        assert abs(sum(r)-1)<tol and abs(sum(b)-1)<tol
        assert h2(b,g)<=16*k*k*D+tol
        assert dist(t,g)<=4*rho*h2(b,g)+tol
        assert H(g)-H(t)<=(1+log(2**k))*4*rho*h2(b,g)+tol
        assert (1+rho)*H(t)-H(r)-rho*H(b)<=9*rho*log(2/rho)*h2(r,b)+tol
        assert (H(r)+rho*H(b)-(1+rho)*avg)/2>=D/4-tol
    return new


def expectation(data,channels):
    for i,ch in enumerate(channels):
        data=np.moveaxis(np.tensordot(ch,data,axes=([1],[i])),0,i)
    return data


def words(n,k,rho):
    # A fixed adaptive tree on words defines a map to its terminal paths.
    B=(1-np.eye(3))/2
    C=np.column_stack([np.eye(3)/2,(1-rho)*B/2,np.full(3,rho/2)])
    data=np.eye(2**k)[rng.integers(0,2**k,size=(3,)*n)]
    initial=old=expectation(data,[B]*n)
    E=np.zeros((3,)*n)
    for i in range(n):
        future=np.moveaxis(data,i,0)
        out=np.zeros((7,)+future.shape[1:])
        for index in np.ndindex(future.shape[1:-1]):
            key=(slice(None),)+index
            out[key]=replace(future[key],rho,k)
        data=np.moveaxis(out,0,i)
        channels=[C]*(i+1)+[B]*(n-i-1)
        cur=expectation(data,channels)
        F=expectation(np.apply_along_axis(H,-1,data)[...,None],channels)[...,0]
        assert np.all(abs(cur-old).sum(axis=-1)/2<=128*k*k*rho*(F-E)+tol)
        E,old=F,cur
    return np.max(abs(old-initial).sum(axis=-1)/2)


if __name__=='__main__':
    rho=1e-8
    for k in [2,3,4]:
        for _ in range(60):
            f=rng.dirichlet([rng.choice([.01,.1,1.,50.])]*2**k,size=3)
            replace(f,rho,k)
            u=f.copy()
            # Same first split with arbitrary replacement of continuations.
            u[:,:2**(k-1)]=rng.dirichlet(np.ones(2**(k-1)),3)*f[:,:2**(k-1)].sum(axis=1)[:,None]
            u[:,2**(k-1):]=f[:,2**(k-1):]
            assert np.max(abs(replace(f,rho,k)[:,:2**(k-1)].sum(axis=1)-
                              replace(u,rho,k)[:,:2**(k-1)].sum(axis=1)))<tol
    for k,n in [(2,3),(3,2)]:
        print('depth,length,max TV / rho',k,n,max(words(n,k,rho) for _ in range(16))/rho)
