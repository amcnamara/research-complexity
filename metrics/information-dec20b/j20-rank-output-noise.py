"""Controls for output noise. Python 3.13, NumPy. No lower-bound source used."""
from fractions import Fraction as F
from itertools import product
from math import comb, ceil, exp, log, sqrt

import numpy as np


def poly(x, c, degree):
    # Evaluate |p(rho exp(i theta))|² using the interval parametrization.
    rho = (1 - sqrt(c)) / (1 + sqrt(c))
    cos = np.clip((2*x-1-c)/(1-c), -1, 1)
    z = rho * (cos + 1j*np.sqrt(1-cos**2))
    term = np.ones_like(z)
    total = term.copy()
    for j in range(1, degree+1):
        term *= z * ((1.5 - j)/j)
        total += term
    return abs(total)**2 / (1+rho)


def noisy(P, tau):
    q = P.shape[0]
    channel = (1-tau)*np.eye(q) + tau/q
    X = P
    for _ in range(P.ndim):
        X = np.tensordot(X, channel, axes=([0], [0]))
    return X


def cut_law(P, g, tau):
    q = P.shape[0]
    eps = 1/8
    N = P.ndim
    X = noisy(P, tau)
    c = (tau/q)**g
    L = ceil(log(3*sqrt(N*q**g)/eps)/(2*sqrt(c)))
    U = np.ones((1, 1))
    psi = np.sqrt(X).ravel()
    assert abs(X.sum()-1)<1e-12
    for t in range(1, N):
        j = min(N-t, g)
        A = X.reshape(q**t, q**j, -1)
        past, tail = A.sum((1, 2)), A.sum((0, 1))
        scales = past[:, None, None] * tail[None, None, :]
        assert np.max(abs(A.sum(1)-scales[:, 0])) < 1e-12
        R = A/scales
        assert c-1e-12 <= R.min() and R.max() <= 1+1e-12
        H = np.sqrt(scales)*poly(R, c, L)
        assert np.linalg.norm(H - np.sqrt(A)) <= eps/sqrt(N)
        r = np.linalg.matrix_rank(P.reshape(q**t, -1), tol=1e-12)
        D = comb(L+r-1, r-1)
        span = np.kron(U, np.eye(q))
        M = span.T @ H.reshape(q**t, -1)
        V, s, _ = np.linalg.svd(M, full_matrices=False)
        assert np.linalg.norm(s[D:]) < 1e-11
        U = span @ V[:, :min(D, (s > 1e-13).sum())]
    U = np.kron(U, np.eye(q))
    phi = U @ (U.T @ psi)
    assert np.linalg.norm(psi-phi) <= eps
    assert abs((phi/np.linalg.norm(phi))**2-psi**2).sum()/2 <= eps
    return N-1


def tables():
    N = 10
    # Uniform conditional on even parity. A single omitted bit suffices.
    parity = np.array([(1-(i.bit_count() % 2))*2**(1-N)
                       for i in range(2**N)]).reshape([2]*N)
    # Independent pairs of copies separated by two positions.
    pairs = np.zeros([2]*8)
    for a, b, c, d in product(range(2), repeat=4):
        pairs[a, b, a, b, c, d, c, d] = 1/16
    # One gap is insufficient on pairs. Observing the copy affects the first bit.
    assert pairs.sum(axis=(1,3,4,5,6,7))[0,1] == 0
    assert noisy(pairs, .2).sum(axis=(1,3,4,5,6,7))[0,1] < .24
    return sum(cut_law(P, g, t) for t in (.12, .5, 1)
               for P, g in [(parity, 1), (pairs, 2)])


def geometry():
    # Any dual coordinate in the simplex. Support is deliberately asymmetric.
    count = 0
    for k in (2, 16, 128, 2048):
        pi = (F(1, 2**k), F(1, 4), F(3, 4)-F(1, 2**k))
        for c in (F(1, 2), F(1, 16), F(1, 2**128)):
            for coeffs in product((c, (1+c)/2, F(1)), repeat=3):
                B = [a*x for a, x in zip(coeffs, pi)]
                p = sum(B)
                z = [w/p for w in B]
                assert c <= p <= 1 and sum(z)==1
                # Norm in S is max |v_i|/pi_i for zero-sum v.
                assert max(abs(x-y)/y for x,y in zip(z,pi)) <= 1/c
                assert min(x/y for x,y in zip(z,pi)) >= c
                count += 1
    return count


def polynomial_grid():
    grid = np.linspace(0, 1, 1001)
    tests = 0
    for c in (1/4, 1/13, 1/256, 2**-16):
        X = c + (1-c)*grid
        for L in (1, 2, 8, 32, 128, 512):
            err = max(abs(poly(X, c, L)-np.sqrt(X)))
            assert err <= 3*exp(-2*sqrt(c)*(L+1)) + 2e-14
            tests += X.size
    return tests


def completed_qubit():
    # Exact unnormalized disk coordinates on all four-site blocks.
    # Apply a letter to a column (total mass, mass Re v, mass Im v).
    matrices = []
    for sign in (1, -1):
        matrices.append(np.array([[1, 0, 0], [0, F(-7,25), F(-24*sign,25)],
                                  [0, F(24*sign,25), F(-7,25)]], object)*F(1,32))
        matrices.append(np.array([[1, F(sign,2), 0], [1,F(sign,2),0],
                                  [0,0,0]], object)*F(1,32))
    matrices.append(np.array([[7,0,0], [F(-1,2), F(7,50),0],
                              [0,0,F(7,50)]], object)*F(1,8))
    delta = np.diag([F(1), F(0), F(0)])
    count = 0
    for t in (F(0), F(1,2**36), F(1,3), F(1)):
        T = [(1-t)*A + (t/5)*delta for A in matrices]
        assert np.array_equal(sum(T), delta)
        for a, b, c, d in product(T, repeat=4):
            num = (d@c@b@a)[0,0]
            for den in (a[0,0]*(d@c)[0,0], (b@a)[0,0]*d[0,0], (c@b@a)[0,0]):
                assert F(1,128)*den <= num <= den
                count += 1
    for v in ((F(1),F(0)), (F(-3,5), F(4,5)), (F(0),F(-1))):
        x = np.array([1,*v], object)
        probe = matrices[1]-matrices[3]
        assert 32*(probe@x)[0] == v[0]
        assert 1024*(probe@matrices[0]@x)[0] == (-7*v[0]-24*v[1])/25
    # Exact finite simulation at tau=1/8 using the four diamond vertices.
    V = np.array([[1,1,1,1],[1,0,-1,0],[0,1,0,-1]], object)
    t = F(1,8)
    kernels = []
    for A in matrices:
        B = ((1-t)*A + (t/5)*delta) @ V
        cols = []
        for mass, x, y in B.T:
            extra = (mass-abs(x)-abs(y))/4
            assert extra >= 0
            cols.append([max(z,0)+extra for z in (x,y,-x,-y)])
        K = np.array(cols,object).T
        assert np.array_equal(V@K, B)
        kernels.append(K)
    assert all(x==1 for x in sum(kernels).sum(axis=0))
    assert (abs((matrices[0]@V)[1:,0]).sum() > matrices[0][0,0])
    return count, len(kernels)*4


if __name__ == "__main__":
    print("grid entries", polynomial_grid())
    print("cuts with nested projections", tables())
    print("exact asymmetric hulls", geometry())
    print("qubit gap ratios", completed_qubit())
