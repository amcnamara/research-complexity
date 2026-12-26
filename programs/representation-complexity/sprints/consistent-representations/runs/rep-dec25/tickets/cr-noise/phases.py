"""Small checks for the phase decomposition, dyadic cells and one common train."""
from fractions import Fraction as F
from math import ceil, log, sqrt

import numpy as np


def polynomial(x, c, k):
    # Squared modulus of a truncated binomial series. The dependence on
    # angle is even, so the product is a polynomial in x of degree k.
    root = sqrt(c/3)
    rho = (1-root)/(1+root)
    cosine = np.clip((2*x-3-c)/(3-c), -1, 1)
    z = rho*(cosine + 1j*np.sqrt(1-cosine*cosine))
    a = v = np.ones_like(z)
    for j in range(1, k+1):
        a = a*((1.5-j)/j)*z
        v = v+a
    return sqrt(3)*(1+root)/2 * np.abs(v)**2


def examples(kind, n, t):
    if kind == "periodic":
        # Each phase is a product; their mixture retains infinite memory.
        out = []
        for p in range(2):
            v = np.ones(1)
            for i in range(n):
                pair = [1-t/2, t/2]
                v = np.kron(v, pair[::-1] if (i+p) % 2 else pair)
            out.append(v/2)
        return np.array(out), 2
    # A mixing Markov chain with transition probabilities in [0.4,0.6].
    x = np.array([[0.5, 0.5]])
    for _ in range(n):
        x = (x[:, None, :]*np.array([[1-t/2, t/2], [t/2, 1-t/2]])).reshape(-1, 2)
        x = x @ np.array([[0.6, 0.4], [0.4, 0.6]])
    return x.sum(axis=1)[None, :], 1


def evaluate(kind, n, t, eps):
    law, g = examples(kind, n, t)
    a = len(law)
    target = np.sqrt(law.sum(axis=0))
    assert abs(np.linalg.norm(target)-1) < 1e-12
    c = (t/2)**g/2
    k = ceil(log(12*sqrt(n*2**g)/eps)/(2*sqrt(c/3)))
    threshold = eps**2/(16*n*a)
    basis = np.ones((1, 1))
    omitted = 0
    cost = 0
    for cut in range(g, n, g):
        x = law.reshape(a, 2**cut, 2**g, -1)
        mu = x.sum(axis=(0, 2, 3))
        nu = x.sum(axis=(1, 2))/law.sum(axis=1)[:, None]
        b = x.sum(axis=(2, 3))/mu
        keep = b >= threshold
        omitted += int((~keep).sum())
        w = np.where(keep, 2.0**np.floor(np.log2(b)), 0)
        assert np.all(w.sum(axis=0) > 0)
        den = mu[:, None]*(w.T @ nu)
        clipped = (x*keep[:, :, None, None]).sum(axis=0)
        assert 1-clipped.sum() <= a*threshold+1e-12
        Y = clipped/den[:, None, :]
        assert Y.min() >= c-1e-12 and Y.max() <= 3+1e-12
        est = np.sqrt(den[:, None, :])*polynomial(Y, c, k)
        A = est.reshape(2**cut, -1)
        B = target.reshape(A.shape)
        cost += np.linalg.norm(A-B)**2
        assert np.linalg.norm(A-B) <= eps/sqrt(n)
        U, s, _ = np.linalg.svd(A, full_matrices=False)
        V = U[:, s > 1e-12]
        prev = np.kron(basis, np.eye(2**g))
        Z, singular, _ = np.linalg.svd(prev.T @ V, full_matrices=False)
        basis = prev @ Z[:, singular > 1e-10]
    exact = target.reshape(len(basis), -1)
    approx = basis @ (basis.T @ exact)
    assert np.linalg.norm(exact-approx)**2 <= cost+1e-12
    approx /= np.linalg.norm(approx)
    assert np.abs(exact**2-approx**2).sum()/2 <= eps
    return omitted


def adverse():
    # Prefix typical for one phase and suffix typical for the other, with
    # two omitted sites in between. The sole unconditional comparison fails.
    v = F(1, 8)
    a, b = (1-v)**10, v**10
    ratio = a*b/((a+b)/2)**2
    assert ratio < v**2/2
    return float(ratio)


if __name__ == "__main__":
    ntests = 0
    dropped = 0
    for kind in ("periodic", "mixing"):
        for n in (6, 8, 10, 12):
            for tau in (0.125, 0.3, 0.75, 1.0):
                dropped += evaluate(kind, n, tau, 0.125)
                ntests += 1
    assert dropped > 0
    print("laws, omitted posterior entries, incompatible phase ratio", ntests, dropped, adverse())
