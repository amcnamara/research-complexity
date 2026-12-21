"""Clock-pair score checks. Python 3.13, NumPy."""
from itertools import product
from fractions import Fraction as F
import numpy as np


def dagger(M):
    return M.conj().T


def unitary(rng, b, real):
    if not real:
        z = rng.normal(size=(b, b))+1j*rng.normal(size=(b, b))
        return np.linalg.qr(z)[0]
    return np.eye(b)[rng.permutation(b)]*rng.choice([-1,1],size=b)


def monomial(p, gates):
    a, b = len(p), len(gates[0])
    out = np.zeros((a,b,a,b),dtype=complex)
    for x in range(a):
        out[p[x],:,x,:] = gates[x]
    return out.reshape(a*b,a*b)


def scores(rng, real):
    a,b,T = 4,3,4
    eye = np.eye(T*a)
    I = np.eye(b)
    dim = a*b*T
    perms = [rng.permutation(a) for _ in range(T)]
    gates = [[unitary(rng,b,real) for _ in range(a)] for _ in range(T)]
    slices = [np.kron(np.eye(T)[i:i+1,:], monomial(perms[i],gates[i]))
              for i in range(T)]
    # The nontrivial sign operator swaps adjacent labels and uses
    # mutually adjoint conditional unitaries, hence is an involution.
    F = []
    for _ in range(a//2):
        U = unitary(rng,b,real)
        F.extend([U,dagger(U)])
    passed = doubled = catches = 0
    for i,j,swap in product(range(T),range(T),range(2)):
        mu = np.arange(a)^swap
        G = F if swap else [I]*a
        target = dagger(slices[i]) @ monomial(mu,G) @ slices[j]
        target = (target+dagger(target))/2
        if i == j and not swap:
            P = np.diag(np.repeat(np.arange(T)==i, a*b))
            assert np.allclose(target,P)
            passed += 1
            continue
        score = np.zeros((dim,dim),complex)
        wrong = np.zeros_like(score)
        mass = np.zeros_like(score)
        used = set()
        for x in range(a):
            z = perms[j][x]
            y = perms[i].argsort()[mu[z]]
            if i==j and x>y:
                continue
            row,col = i*a+y,j*a+x
            assert row!=col and used.isdisjoint({row,col})
            used.update([row,col])
            V = dagger(gates[i][y]) @ G[z] @ gates[j][x]
            H,K = (V+dagger(V))/2,(V-dagger(V))/(2j)
            for coin,B in enumerate((H,K)):
                for alice in (-1,1):
                    v = (eye[row]+(1j if coin else 1)*alice*eye[col])/np.sqrt(2)
                    A = np.outer(v,v.conjugate())
                    for bob in (-1,1):
                        E = (I+bob*B)/2
                        assert np.linalg.eigvalsh(E).min() >= -1e-12
                        effect = np.kron(A,E)/2
                        coeff = alice*bob*(2 if i==j else 1)
                        mass += effect
                        score += (-1)**coin*coeff*effect
                        wrong += coeff*effect
        for row in set(range(T*a))-used:
            mass += np.kron(np.outer(eye[row],eye[row]),I)
        assert np.allclose(mass,np.eye(dim))
        assert np.allclose(score,target)
        passed += 1
        if i==j:
            assert not np.allclose(score/2,target)
            doubled += 1
        catches += int(not np.allclose(wrong,target))
    return passed,doubled,catches


def budget():
    for m in range(1,513):
        L = 9*m+1
        alpha = F(1,4*L)
        w = 4*L-1-alpha
        tau = F(1,L**10)
        e = 64*w*L**4*tau
        eta = 2*w*tau
        assert e < F(256,L**5) and eta < F(8,L**9)
        if m >= 2:
            assert 3*e < alpha/2

if __name__=="__main__":
    rng = np.random.default_rng(21122026)
    print("triple tests, doubling controls, sign traps",
          np.sum([scores(rng,case) for _ in range(10) for case in (True,False)],axis=0))
    budget()
    print("512 exact budgets")
