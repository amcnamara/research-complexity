"""Numerical controls. Exact dimension-independent estimates are in the note."""
from itertools import product
from math import sin, cos, sqrt, log, log1p
import numpy as np

rng = np.random.default_rng(20261220)


def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]


def entropy(weights):
    assert min(weights) > -1e-11 and abs(sum(weights)-1) < 1e-10
    return -sum(w*log(w) for w in weights if w>0)


def cmi(state, M, side):
    # Work directly with a pure state; R is the four-dimensional reference at axis 0.
    def S(axes):
        other = tuple(i for i in range(state.ndim) if i not in axes)
        order = axes+other
        dim = int(np.prod([state.shape[i] for i in axes]))
        Z = state.transpose(order).reshape(dim,-1)
        return entropy(np.linalg.svd(Z,compute_uv=False)**2)
    return (S((M,side))+S((0,side))-S((side,))-S((M,0,side)))/log(2)


def probe(angle):
    # Physical order X, Y, probe. After Bob's isometry: X, Y, return, kept half.
    c,s = cos(angle),sin(angle)
    I = np.eye(4)
    X = np.eye(2)[::-1]
    Z = np.diag([1,-1])
    phi = np.eye(2)/sqrt(2)
    singlet = np.array([[0,1],[-1,0]])/sqrt(2)
    expected = entropy([c*c,s*s])/log(2)
    for R in (I, unitary(4)):
        before = np.zeros((4,2,2,2),complex)
        after = np.zeros((4,2,2,2,2),complex)
        for x,y in product((0,1),repeat=2):
            ref = R[:,2*x+y]/2
            before[:,x,y,:] = np.outer(ref,[c,(-1)**x*s])
            op = np.stack([phi,(-1)**y*singlet])
            after[:,x,y,:,:] = np.einsum('ri,ijk->rjk',before[:,x,y,:],op)
            answer = np.kron((Z,X)[x],(Z+(-1)**y*X)/sqrt(2))
            conditional = 4*ref.conj()@after[:,x,y,:,:].reshape(4,4)
            score = (-1)**(x*y)*np.vdot(conditional,answer@conditional).real
            assert abs(score-(c*c-s*s+2*c*s)/sqrt(2)) < 1e-12
        assert abs(cmi(before,3,2)-expected) < 1e-11
        assert abs(cmi(after,3,1)-expected) < 1e-11
    a = c*s-s*s
    exact = -(s*s)*log(s*s)-(1-s*s)*log1p(-s*s)
    return exact/(2*a*a*log(2))+log(sqrt(2)*a)/log(2)


def filtered(m,L,b,noise):
    # Paired low and high groups, repeated positive eigenvalues and exact zeroes.
    n = 2*m
    heavy = np.exp(-(np.arange(m)%4) * 0.35)
    light = heavy*np.exp(-L + np.arange(m)%3 - 1)
    light[::5] = 0
    lam = np.concatenate([heavy, light])
    lam /= sum(lam)
    root = np.sqrt(lam)
    Q = unitary(m)
    H = np.zeros((n,n),complex)
    H[:m,m:], H[m:,:m] = Q,Q.conj().T
    E = root[:,None]*H.T*root[None,:]
    assert abs(np.trace(E)) < 1e-13
    J = entropy(lam)-sum(entropy(np.linalg.eigvalsh(np.diag(lam)+sign*E))
                         for sign in [-1,1])/2
    idx = np.where(lam>0)
    logp = np.zeros(n)
    logp[idx] = np.log(lam[idx])
    drop = logp[None,:]-logp[:,None]
    support = (lam[:,None]*lam[None,:] > 0)
    j,i = np.where((drop>0)&support)
    price = sum(lam[j]*abs(H[j,i])**2*drop[j,i]/(-np.expm1(-drop[j,i])))
    assert J+1e-11 >= price > 0
    D = np.diag(np.r_[np.ones(m)*1j,np.zeros(m)])
    W = unitary(n)
    D = (1-noise)*D + noise*(W-W.conj().T)/2
    A = D.T
    discrepancy = np.linalg.norm(D*root[None,:]-root[:,None]*A.T)**2
    T = H @ D
    t = np.minimum(abs(L-drop)/b,1.)
    g = (1-t)**3*(1+3*t+t*t)*support
    N = np.clip((4*b+2-abs(L-drop))/2,0,1)*support*H
    V = g*T
    assert np.linalg.norm(V,ord=2) <= 1+1e-10
    def rows(M):
        return np.linalg.norm(root[:,None]*M)**2
    assert rows(N)*(L-4*b-2) <= price+1e-11
    far = ((abs(drop)>3*b) | (lam[:,None]==0)) & (lam[None,:]>0)
    F = far*D
    tail = np.linalg.norm(F*root[None,:])**2
    assert tail <= 2*discrepancy+3*np.exp(-3*b)+1e-11
    remainder = g*((H-N)@F)
    assert np.linalg.norm(V-g*(N@D)-remainder) < 1e-10
    assert rows(remainder) <= np.exp(-L+b)*(1+sqrt(4*b+1))**2*tail+1e-12
    assert rows(g*(N@D)) <= rows(N)+1e-12
    assert rows(V)>0
    return J-price


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("quadratic coefficient estimates", [round(probe(t),8) for t in (.05,.01,.001,.0001,1e-6)])
    gaps = [filtered(m,L,b,z) for m,(L,b),z in
            product((3,8,32,64),((8,1),(14,2),(20,3)),(0,.0001,.2))]
    print(len(gaps),"complex filter checks, minimum entropy slack", min(gaps))
