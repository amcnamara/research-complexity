"""Probe simultaneous marginal caps after local restrictions and SVD."""
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(210100)

def matrix(n, m):
    return rng.normal(size=(n,m)) + 1j*rng.normal(size=(n,m))

def cut(a,d):
    u,s,v = np.linalg.svd(a,full_matrices=False)
    return (u[:,:d]*s[:d])@v[:d]

def energy(a):
    return float(np.vdot(a,a).real)

def probe(d, scale):
    # Global perturbation can be heavily concentrated on a tiny sector.
    w = matrix(48,d)@matrix(d,17)
    w /= np.linalg.norm(w)
    w[-1] *= scale
    x = w.copy()
    x[-4:] += matrix(4,17)*1e-3
    x = x.reshape(12,4,17)
    approx = np.array([cut(a,d) for a in x])
    assert energy(x-approx) <= energy(x-w.reshape(x.shape)) + 1e-13
    for a,b in zip(x,approx):
        for y,z in [(a,b),(a.T,b.T)]:
            h = y@y.conj().T-z@z.conj().T
            assert np.linalg.eigvalsh(h).min() >= -1e-12
    # The conditions must be imposed after local restriction. A global
    # rank-one truncation can populate a formerly empty joint cell.
    a = np.array([[1.,1.],[1.,0.]])
    assert abs(cut(a,1)[1,1]) > .4
    assert cut(a[1:,:],1)[0,1] == 0

for rank in range(1,4):
    for power in range(20):
        probe(rank, 2.**(-power))

for L in range(10,1010):
    alpha=F(1,4*L)
    e=F(1,256*L)
    tail=F(1,512*L*L)**2
    assert L*(4*L-1-alpha)*tail < e*e
    assert e+(4+3*e)*(3*e) <= 16*e
    assert 1-alpha+16*e < 1-4*e
    assert (2*512**2*L**4)*tail/2 == 1

print("60 concentrated perturbations, 1440 marginal PSD tests, joint-cell control, 1000 exact budgets")
