"""Finite controls for the stationary-noise comparison. Requires NumPy."""
from fractions import Fraction as F
from itertools import product
from math import pi
import numpy as np


def phase_test():
    # Three ergodic components but four tail atoms, including two swapped by shift.
    roots = ('00', '11', '01', '10')
    mu = [F(1, 3), F(1, 6), F(1, 4), F(1, 4)]
    assert sum(mu) == 1 and mu[2] == mu[3]
    checks = 0
    for noise in (F(0), F(1, 3), 1-F(1, 2**16)):
        # Hidden state stores a tail atom and then advances one letter.
        A = []
        for bit in '01':
            X = np.full((4,4), F(0), dtype=object)
            for j, atom in enumerate(roots):
                X[j,roots.index(atom[::-1])] = noise/2 + (1-noise)*int(bit == atom[0])
            A.append(X)
        assert np.array_equal(np.array(mu) @ sum(A), mu)
        H = np.full((4,4), F(0), dtype=object)
        for n in range(1,8):
            for word in product(range(2),repeat=n):
                x = np.array(mu)
                for b in word:
                    x = x @ A[b]
                expected = F(0)
                for weight, label in zip(mu, roots):
                    v = weight
                    for j,b in enumerate(word):
                        v *= noise/2 + (1-noise)*int(b == int(label[j%2]))
                    expected += v
                assert sum(x) == expected
                if n == 4:
                    H[2*word[0]+word[1],2*word[2]+word[3]] = expected
                checks += 1
        # Independent direct channel computation for the two-by-two word cut.
        E = np.array([[1-noise/2,noise/2],[noise/2,1-noise/2]],object)
        R = np.kron(E,E)
        assert np.array_equal(H,R @ np.diag([mu[0],mu[2],mu[3],mu[1]]) @ R.T)
        assert E[0,0]*E[1,1]-E[0,1]*E[1,0] == 1-noise > 0
    return checks


def slow_mixing():
    # Binary stationary symmetric Markov source with eigenvalue a.
    # The predictive hull is the segment indexed by the previous hidden sign.
    blocks = []
    for a in (F(1,2),F(7,8),F(63,64),F(255,256)):
        n = 1
        while a**n > F(1,2):
            n += 1
        assert a**(n-1)>F(1,2)
        blocks.append(n)
        for bias in (F(-1),F(0),F(1,3),F(1)):
            for sign in (+1,-1):
                u = F(1,2)
                t = (1+sign*bias*a**n)/2
                assert u/2 <= t <= 3*u/2
    return blocks


def binary(m, replacement, exact=False):
    delta = F(1,8*m**3)
    if exact:
        assert m == 4
        V = np.array([[1,0],[0,1],[-1,0],[0,-1]],object)
    else:
        delta = float(delta)
        phase = np.arange(m)*(2*pi/m)
        V = np.column_stack([np.cos(phase),np.sin(phase)])
    # Sum exactly over signs and the two possible reporting rules.
    A = np.full((2,m,m),F(0),dtype=object if exact else float)
    for k in range(m):
        for b,y in enumerate((-1,1)):
            A[b,k,(k+1)%m] += (1-delta)/2
            for s,t in product((-1,1),repeat=2):
                p = delta*(1+s*V[k,0])/4
                h = (1-replacement)*(int(y==s)+int(y==t))/2 + replacement/2
                A[b,k,0 if t==1 else m//2] += p*h
    M = A[0]+A[1]
    G = A[1]-A[0]
    one = np.array([F(1)]*m,dtype=M.dtype)
    def match(x,y):
        if exact:
            assert np.all(x==y)
        else:
            assert np.max(abs(x-y))<3e-14
    match(M@one,one)
    match(M@V,(1-delta)*np.roll(V,-1,axis=0))
    a = (1-replacement)*delta/2
    match(G@one,a*V[:,0])
    match(G@V[:,0],a*one)
    match(G@V[:,1],0*one)
    h = G@one
    seq = []
    for n in range(2*m+1):
        z = sum(G@h)/m
        theory = a*a*(1-delta)**n*V[n%m,0]
        if exact:
            assert z == theory
        else:
            assert abs(z-theory) <= 1e-8*a*a
        seq.append(z)
        h = M@h
    if exact:
        assert seq[0]*seq[2]-seq[1]**2 == -a**4*(1-delta)**2 < 0
    else:
        radius = 1/(2*m)
        osc = np.hypot(*(V-np.roll(V,1,axis=0)).T).min()
        assert osc > 2*radius
        assert 2*(1-(1-delta)**(m-1)) <= radius**2
    return len(seq)


if __name__ == '__main__':
    print("conditional phase words",phase_test())
    print("exact mixing block lengths",slow_mixing())
    print("exact lag checks", sum(binary(4,t,True) for t in (F(0),F(1,2),1-F(1,2**768))))
    print("numerical lag checks",sum(binary(m,t) for m in range(4,50,2)
                                      for t in (.0,.25,.5,.875)))
