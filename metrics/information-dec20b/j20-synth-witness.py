"""Stress test the two-row orthogonal gauge and same-input sign correction."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log2

import numpy as np


def train(P, t):
    # Right bases from full unfoldings, thus nonuniform.
    bases = []
    N = int(log2(P.size))
    for k in range(t, N+1):
        _, s, V = np.linalg.svd(P.reshape(2**k, -1), full_matrices=False)
        r = sum(s > s[0]*1e-11)
        assert r <= 3
        bases.append(V[:r])
    bases[-1] = np.ones((1,1))
    cores = []
    for a,b in zip(bases,bases[1:]):
        core = a.reshape(len(a),2,-1) @ b.T
        for i in range(2):
            assert np.linalg.norm(core[:,i,:], ord=2) <= 1+1e-10
        cores.append(core)
    return bases[0], cores


def rounded(rows, basis, cores, eta, N):
    bits = ceil(log2(8*(N+1)*3*2**N/eta))
    scale = 2**bits
    assert bits < 46
    initial = np.rint((rows@basis.T)*scale).astype(object)
    initial = np.array([[int(v) for v in row] for row in initial],dtype=object)
    branches = [initial]
    for core in cores:
        mats = [np.vectorize(int,otypes=[object])(np.rint(core[:,i,:]*scale))
                for i in range(2)]
        branches = [x@a for x in branches for a in mats]
    y = np.hstack(branches)/scale**(len(cores)+1)
    assert np.max(abs(y-rows).sum(axis=1)) <= eta
    return y.astype(float)


def case(N,t,length,rng):
    # Mixture of three product states, with one rare component.
    P = np.zeros(2**N)
    for weight, prob in [(0.125,0.125),(0.874,0.5),(0.001,0.875)]:
        P += np.array([weight*prob**j.bit_count()*(1-prob)**(N-j.bit_count())
                       for j in range(2**N)])
    P = P.reshape(2**t,-1)
    pi, mu = P.sum(axis=1), P.sum(axis=0)
    Phi = rng.integers(-2,3,(len(mu),length))/2
    if length>=2:
        Phi[:,1] = Phi[:,0]
    p = P/pi[:,None]/mu
    C = np.eye(length)+(Phi.T*mu)@Phi
    A = ((p-1)*mu)@Phi@np.linalg.inv(C)
    g = 1+A@Phi.T
    h = rng.choice([-1,1],len(mu))
    v = (p-g)@(mu*h)
    norm = np.sqrt(pi@(v*v))
    assert norm > 1e-10
    u = v/norm
    b = (pi*u)@g
    assert mu@(b*b) <= 4+1e-10
    rows = np.stack([u@P,mu])
    target = rows[0]-mu*b
    assert abs(target@h-norm)<1e-10
    coefs = np.r_[(pi*u).sum(),(pi*u)@A]
    coefs = np.rint(coefs*2**18)/2**18
    approx = rounded(rows,*train(P,t),1e-5,N)
    score = approx[0]-approx[1]*(coefs[0]+Phi@coefs[1:])
    replacement = np.sign(score)
    gain = np.sqrt(pi@(((p-g)@(mu*replacement))**2))
    assert gain+2*np.linalg.norm(score-target,1)+1e-10>=norm
    assert gain+1e-3>=norm


def rare(k):
    # Unit L2 direction exactly on prefix of probability 2^(-2k).
    H = 2**k
    pi = F(1,H**2)
    assert pi*H**2==1
    B = 2**(k//2)
    assert pi*(H-B) <= F(1,B)
    # Move a small amount of probability from common to rare.
    eta = F(1,2*H)
    assert eta*H == F(1,2)
    assert (pi+eta)*B-pi*B <= eta*B


if __name__=="__main__":
    rng = np.random.default_rng(867)
    cases = list(product(range(5,10), (1,2,3), (0,1,4,12)))
    for args in cases:
        case(*args,rng)
    for k in range(1,513):
        rare(k)
    for x,y,h in product(range(-8,9),range(-8,9),range(-1,2)):
        s = int(y>0)-int(y<0)
        assert x*h <= x*s+2*abs(x-y)
    print(len(cases),"orthogonal trains, 512 rare laws, 867 sign comparisons")
