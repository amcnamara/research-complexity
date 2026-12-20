"""Numerical trimming and exact incidence and grouped-cut tests."""
from itertools import product
from math import log
import numpy as np


def trim():
    rng = np.random.default_rng(1202)
    n = 8
    for rep in range(64):
        base = rng.random((3,n))
        bits = np.array(list(product(range(2),repeat=n)))
        laws = np.where(bits[:,None,:],base,1-base).prod(axis=2)
        P = .91*laws[:,0]+.08*laws[:,1]+.01*laws[:,2]
        H = P.copy()
        budget = 0
        for j in range(1,n):
            p = P.reshape(2**j,-1)
            w = rng.random(2)+[20,1]
            f = (laws[:,:2]@(w/w.sum())).reshape(p.shape)
            a = np.minimum(1,np.sqrt(p.sum(axis=1)/f.sum(axis=1)))
            b = np.minimum(1,np.sqrt(p.sum(axis=0)/f.sum(axis=0)))
            trimfit = a[:,None]*f*b[None,:]
            alpha = abs(p-f).sum()/2
            loss = 1-np.minimum(p,trimfit).sum()
            assert loss <= 2*alpha+1e-13
            budget += alpha
            H = np.minimum(H,trimfit.ravel())
        assert H.sum() >= 1-2*budget-1e-13
        for j in range(1,n):
            p = P.reshape(2**j,-1)
            ref = p.sum(axis=1)[:,None]*p.sum(axis=0)[None,:]
            assert (H.reshape(p.shape)**2/ref).sum() <= 2+1e-12
    print("448 simultaneous cut tests")


def crossing():
    cases = 0
    for d in range(1,5):
        q = 3
        Q = q**d
        joint = np.ones((Q,Q),dtype=np.int64)+Q*np.eye(Q,dtype=np.int64)
        for i in range(1,2*d):
            c = min(i,2*d-i)
            rows = joint.reshape(q**i,-1)
            a = np.arange(rows.shape[0])
            b = np.arange(rows.shape[1])
            # Copied coordinates left without their partners: compare in order.
            left = a if i<=d else (a//q**(i-d))%q**c
            right = b%Q//q**(d-i) if i<=d else b
            event = left[:,None]==right[None,:]
            assert rows[event].sum()*2 >= rows.sum()
            assert (np.outer(rows.sum(axis=1),rows.sum(axis=0))[event].sum()
                    *q**c == rows.sum()**2)
            cases += 1
    print(cases, "exact rare-copy cuts")
    for exponent, width in product(range(1,9), repeat=2):
        d = exponent+width+2
        for a in range(max(1,d-width),d+1):
            assert min(a,2*d-a)-exponent >= 2
    for t in (16,64,256,1024):
        print("log q",t,"event loss lower",round((2*t-log(t)-1)/t,5))


def affine():
    for l in (2,3,5,7,11,13):
        a,b = np.divmod(np.arange(l*l),l)
        B = ((a[:,None]*a[None,:]+b[:,None]-b[None,:])%l==0).astype(np.int64)
        assert np.all(B.sum(axis=0)==l) and np.all(B.sum(axis=1)==l)
        C = 1-l*B
        assert np.array_equal(C@C.T,l*l*(l*np.eye(l*l,dtype=np.int64)
                                             -(a[:,None]==a[None,:])))
        for keep in (1-B,(1-B)*(b[None,:] <= l//2)):
            assert np.sum(C*keep)==np.sum(keep)
    print("6 exact incidence identities and 12 sublaw pairings")


if __name__ == '__main__':
    trim()
    crossing()
    affine()
