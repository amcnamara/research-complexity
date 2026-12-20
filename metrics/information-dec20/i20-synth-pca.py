"""Exact-rational Jacobi checks and numerical risk diagnostics. Python + NumPy."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

import numpy as np


def jacobi(H, tol):
    m = len(H)
    V = np.eye(m, dtype=object)
    A = H.copy()
    steps = 0
    while True:
        off = [(A[i, j], i, j) for i in range(m) for j in range(i)]
        if 2*sum(b*b for b, _, _ in off) <= tol**2:
            assert np.array_equal(V.T @ V, np.eye(m, dtype=object))
            assert np.array_equal(V.T @ H @ V, A)
            return V, A.diagonal(), steps
        b, i, j = max(off, key=lambda row: abs(row[0]))
        left, right = F(0), F(1)
        while True:
            t = (left+right)/2
            c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            new = (A[j, j]-A[i, i])*c*s + b*(c*c-s*s)
            if 2*abs(new) <= abs(b):
                break
            if new*b > 0:
                left = t
            else:
                right = t
        R = np.eye(m, dtype=object)
        R[i, i], R[i, j], R[j, i], R[j, j] = c, -s, s, c
        A = R.T @ A @ R
        assert A[i, j] == new
        V = V @ R
        steps += 1


def reciprocal(z, bits):
    # Round 1/sqrt(z) down on the dyadic grid.
    a = F(2**(2*bits), 1)/z
    return F(isqrt(a.numerator//a.denominator), 2**bits)


def run(cols, law, D, tau, perturb):
    m = len(cols)
    X = np.array(cols, dtype=object).T
    G = X.T @ X / F(m)
    assert all(g == F(1, m) for g in G.diagonal())
    H = G+perturb
    tol = F(1, 2**15)
    V, eig, steps = jacobi(H, tol)
    order = sorted(range(m), key=lambda i: -eig[i])[:D]
    keep = [i for i in order if eig[i] >= tau]
    H2 = V @ np.diag(eig) @ V.T
    assert sum(x*x for x in (H-H2).flat) <= tol**2
    eta = float(tol + m*max(abs(x) for x in perturb.flat))
    assert eta < tau
    factors = [reciprocal(m*eig[i], 24) for i in keep]
    for a, i in zip(factors, keep):
        assert (1-F(1, 2**16))**2 <= a*a*m*eig[i] <= 1
    coef = V[:, keep] @ np.diag(factors)
    basis = np.asarray(X @ coef, float)
    clean = np.asarray(X, float)
    C = sum(prob*np.outer(v,v) for prob,v in law)
    C = np.asarray(C, float)
    if keep:
        U, _, Vt = np.linalg.svd(basis, full_matrices=False)
        polar = U @ Vt
        assert np.linalg.norm(basis-polar, 2) <= eta/float(tau)+2**-15
        proj = polar @ polar.T
        assert np.linalg.norm(np.asarray(coef, float), 2)*np.sqrt(m) <= float(tau)**(-.5)+1e-10
    else:
        proj = np.zeros_like(C)
    captured = np.trace(proj @ C)
    hs = np.linalg.norm(C-clean @ clean.T/m)
    best = np.linalg.eigvalsh(C)[-D:].sum()
    assert float(sum(eig[keep]))-D*eta-D**.5*hs <= captured+1e-10
    assert best-captured <= 2*D**.5*hs+D*(float(tau)+2*eta)+1e-10
    return steps, len(keep), captured


if __name__ == "__main__":
    a, b, c = np.eye(3, dtype=object)
    u = [F(3, 5), F(4, 5), F(0)]
    fair = [(F(1, 2), a), (F(1, 2), b)]
    rare = [(F(499, 1000), a), (F(1, 2), b), (F(1, 1000), c)]
    count = steps = 0
    for choices in product((0, 1), repeat=4):
        for D in [1, 2, 3]:
            for law in [fair, rare]:
                v = run([[a, b][j] for j in choices], law, D, F(1, 8),
                        np.zeros((4, 4), dtype=object))
                steps += v[0]
                count += 1
    perturb = -F(1, 2**17)*np.eye(5, dtype=object)
    for tau in [F(1, 32), F(1, 5), F(1, 2), F(3, 4)]:
        choice = run([a, a, b, u, c], rare, 3, tau, perturb)
        steps += choice[0]
        count += 1
    print(f"{count} checks, {steps} Jacobi steps. Ties, omitted rare mode, duplicate rows, negative eigenvalue.")
