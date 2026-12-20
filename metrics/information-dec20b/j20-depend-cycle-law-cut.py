"""Replica covariance and disjoint-column reconstruction controls."""
from itertools import combinations, product
from math import log

import numpy as np


def replica(rng):
    checked = 0
    for n in range(2, 8):
        a = rng.normal(size=(n, n))/5
        J = a+a.T
        f = rng.normal(size=n)
        for bits in product((0, 1), repeat=n):
            P = np.flatnonzero(bits)
            R = np.flatnonzero(1-np.array(bits))
            if not len(P)*len(R):
                continue
            sig = np.array(list(product((-1, 1), repeat=n)), dtype=float)
            z = sig*(2*np.array(bits)-1)
            def score(x):
                return x@f + (x*(x@J)).sum(1)/2
            ll = score(sig)+score(-sig)+score(z)+score(-z)
            w = np.exp(ll-np.max(ll))
            w /= w.sum()
            H = score(sig)
            C = (sig.T*w)@sig
            assert np.abs(sig.T@w).max() < 1.e-11
            assert np.abs(C[np.ix_(P, R)]).max() < 1.e-11
            M = J[np.ix_(P, R)]
            var = (w*(H-w@H)**2).sum()
            e = np.trace(C[np.ix_(P, P)]@M@C[np.ix_(R, R)]@M.T)
            assert var+1.e-9 >= e
            projected = (sig[:, P]*(sig[:, R]@M.T)).sum(1)
            assert abs(e-w@(projected**2)) < 1.e-9
            checked += 1
    return checked


def disjoint_sets(N, size):
    for k in range(1+N//2):
        for I in combinations(range(N), k):
            rest = [j for j in range(N) if j//size not in {i//size for i in I}]
            for J in combinations(rest, k):
                yield I, J


def pivots(rng):
    checked = 0
    for size, n in ((1, 8), (2, 4)):
        for _ in range(10):
            N = size*n
            u = rng.integers(-25, 25, size=(N, 2))
            x = rng.normal(size=(N, N))
            A = x+x.T+u@u.T
            lam = rng.uniform(2., 8.)
            def volume(pair):
                i, j = pair
                return abs(np.linalg.det(A[np.ix_(i,j)]))/lam**len(i)
            i, j = max(disjoint_sets(N, size), key=volume)
            k = len(i)
            if k:
                p = A[np.ix_(i, j)]
                assert np.linalg.svd(p, compute_uv=False)[k//2] >= lam/4-1.e-7
                A -= A[:, j]@np.linalg.solve(p, A[i,:])
            S = set(a//size for a in i+j)
            rest = [a for a in range(N) if a//size not in S]
            A = A[np.ix_(rest, rest)]
            for a, b in disjoint_sets(len(rest), size):
                assert volume((a,b)) <= 1+1.e-7
                checked += 1
    return checked


def fit(rng):
    tests = 0
    for d in (1, 2, 4):
        n = 6
        q = rng.normal(size=(d*n, d*n))
        def coords(S):
            return [i*d+j for i in S for j in range(d)]
        def val(S):
            S = set(S)
            M = q[np.ix_(coords(sorted(S)), coords(sorted(set(range(n))-S)))]
            return np.linalg.slogdet(np.eye(len(M))+M@M.T)[1]/2
        for mask in product((0,1), repeat=n):
            S = np.flatnonzero(mask).tolist()
            R = np.flatnonzero(1-np.array(mask)).tolist()
            total = 0.
            for i in R:
                H = coords(S)
                T = coords([j for j in R if j!=i])
                B = q[np.ix_(H,T)]
                g = q[np.ix_(coords([i]),T)]
                w = np.linalg.solve(np.eye(len(H))+B@B.T, B@g.T).T
                err = g-w@B
                innovation = np.linalg.slogdet(np.eye(d)+w@w.T+err@err.T)[1]/2
                leak = val(S)-np.linalg.slogdet(np.eye(len(H))+B@B.T)[1]/2
                assert abs(innovation-leak+val(S)-val(S+[i])) < 1.e-8
                assert (err*err).sum() <= np.expm1(2*innovation)+1.e-8
                total += leak
                tests += 1
            assert total <= val(S)+1.e-8
    return tests


if __name__ == "__main__":
    gen = np.random.default_rng(12027)
    print("replica masks", replica(gen))
    print("disjoint residual minors", pivots(gen))
    print("Gaussian insertions", fit(gen))
