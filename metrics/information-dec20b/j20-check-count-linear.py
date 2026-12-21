"""Strip-boundary tests and full-word quadratic reweighting on all sections."""
import numpy as np
from itertools import product


def log_normalize(x):
    y = x-x.max()
    return y-np.log(np.exp(y).sum())


def cubic(x):
    return 1 - 2*((x[:,0]+x[:,1]+x[:,2:5].prod(1)+x[:,5:8].prod(1))%2)


def boundary():
    # All masks of 2 guard bits and 2 triples. A random quadratic has
    # interactions between all coordinates, including across triples.
    x = np.array(list(product((0,1),repeat=8)))
    chi = cubic(x)
    rng = np.random.default_rng(127)
    q = log_normalize(np.sum((x@rng.normal(size=(8,8)))*x, axis=1))
    for i,s in enumerate(x):
        a = np.arange(256)^i
        r = int(s[2:5].sum()==2)+int(s[5:8].sum()==2)
        order = np.argsort((x[:,s==0]@(2**np.arange(8-s.sum())))*2**s.sum()+
                           (x[:,s==1]@(2**np.arange(s.sum()))))
        def matrix(y):
            return y[order].reshape(2**(8-s.sum()),-1)
        mat = matrix(chi*chi[a])
        # Verify all nonzero eigenvalues of normalized T T* exactly.
        gram = mat@mat.T
        assert np.array_equal((gram@gram)*2**r, gram*256)
        assert gram.trace() == 256
        logp = log_normalize(q+q[a])
        c = matrix(logp)
        assert np.max(np.abs(c-c[:,0:1]-c[0:1,:]+c[0,0])) < 1e-12
        for t in (0, 1/3, 3, 127):
            z = 1+1j*t
            val = np.exp((1-z/2)*logp-z/2*np.log(256))
            assert abs(val@(chi*chi[a])) <= 2**(-r/2)+1e-11
    return len(x)


def sections():
    # Scaled-down cap k=1. Five pairs and active exactly when all mixed.
    x = np.array(list(product((0,1), repeat=10)))
    w = x[:,0::2]+x[:,1::2]
    active = (w==1).all(1)
    v = x[:,0::2]
    chi = active*(1-2*((v[:,0]+v[:,1]+v[:,2:].prod(1))%2))
    assert chi.sum()==0 and (x.T@chi==0).all()
    # Force mass onto the active slice, away, and across it.
    rng = np.random.default_rng(71)
    en = np.sum((x@rng.normal(size=(10,10)))*x,axis=1)
    tested = 0
    for c in (-200, -8, 0, 8, 200):
        q = log_normalize(en-c*((w-1)**2).sum(1))
        log_active = np.logaddexp.reduce(q[active])
        for re in (0, .01, .3, .99, 1):
            for im in (-30, -.1, 0, .25, 20):
                z = re+1j*im
                # Divide out the deterministic mass factor before exponential.
                zlog = (1-z/2)*q[active]-z/2*np.log(len(x))
                logscale = re/2*np.log(active.sum()/len(x))+(1-re/2)*log_active
                val = np.exp(zlog-logscale)@chi[active]
                assert abs(val) <= (13/16)**(re/4)+1e-10
                tested += 1
    return tested


if __name__ == "__main__":
    print(boundary(), "exact Gram tests,", sections(), "whole-word strip tests")
