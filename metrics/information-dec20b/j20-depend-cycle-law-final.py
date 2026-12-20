"""Numerical controls for the integrated covariance argument. Uses NumPy only."""
from itertools import product
from math import log

import numpy as np


def quadrature():
    h, w = np.polynomial.hermite.hermgauss(22)
    noise = np.array(list(product(h, repeat=2))) * np.sqrt(2)
    weight = np.outer(w, w).ravel() / np.pi
    t, wt = np.polynomial.legendre.leggauss(14)
    return noise, weight, (t+1)/2, wt/2


noise, weight, ts, ws = quadrature()


def channel(A):
    signs = np.array(list(product((-1., 1.), repeat=A.shape[1])))
    values = signs @ A.T
    K = np.zeros((2, 2))
    area = 0.
    for t, w in zip([*ts, 1.], [*ws, 0.]):
        shifted = np.sqrt(t)*values
        y = (shifted[:, None]+noise[None, :]).reshape(-1, 2)
        mass = np.tile(weight/len(signs), len(signs))
        ll = y @ shifted.T - (shifted**2).sum(axis=1)/2
        a = ll.max(axis=1, keepdims=True)
        L = np.exp(ll-a)
        logmean = a[:, 0]+np.log(L.mean(axis=1))
        mean = (L/L.sum(axis=1, keepdims=True)) @ values
        truth = np.repeat(values, len(weight), axis=0)
        C = ((truth-mean).T*mass)@(truth-mean)
        info = mass @ (np.sum(y*truth, axis=1)*np.sqrt(t)
                       - t*np.sum(truth**2, axis=1)/2 - logmean)
        area += w*info/(2*t)
        K += w*C/2
    assert abs(info-np.trace(K)) < 1.e-6
    return K, info, area


def minimum_projector(A, F):
    # Equality A^t B=F^t G only. No invertibility of A or B on the chosen side.
    u, s, v = np.linalg.svd(A, full_matrices=True)
    r = np.sum(s > 1.e-8)
    if not r:
        return np.eye(A.shape[0])
    base = (F @ v[:r].T)/s[:r]
    fibers = F @ v[r:].T
    if fibers.shape[1]:
        base -= fibers @ (np.linalg.pinv(fibers, rcond=1.e-10) @ base)
    w, z = np.linalg.eigh(base.T@base)
    op = u[:, :r] @ z[:, w>1]
    return op@op.T+u[:, r:]@u[:, r:].T


def projections():
    rng = np.random.default_rng(291)
    checks = 0
    for r in range(1, 6):
        for a, b in product(range(1, 8), repeat=2):
            A = rng.normal(size=(r, a))
            B = rng.normal(size=(r, b))
            if a >= 3:
                A[:, -1] = A[:, 0]+A[:, 1]
            R = rng.normal(size=(b+1, b))
            F = R @ B.T @ A
            G = np.linalg.pinv(R).T
            # Extra directions in F which never reach G.
            F += (np.eye(b+1)-R@np.linalg.pinv(R))@rng.normal(size=F.shape)
            assert np.allclose(F.T@G, A.T@B)
            P = minimum_projector(A, F)
            assert np.allclose(P@P, P)
            assert np.linalg.eigvalsh(F.T@F-A.T@P@A).min() >= -1.e-7
            assert np.linalg.eigvalsh(G.T@G-B.T@(np.eye(r)-P)@B).min() >= -1.e-7
            checks += 1
    return checks


def masks():
    A = np.array([[.48, .23, .23], [0., .51, -.51]])
    B = np.diag([1., -1.]) @ A
    I = np.eye(2)
    # Congruence undoing an ill-balanced pair without changing the score.
    T = np.diag([7., .25])
    L, R = np.linalg.solve(T, A), T.T@B
    assert np.allclose(L.T@R, A.T@B)
    S = list(product((0, 1), repeat=3))
    left, right = {}, {}
    pairs = 0
    for mask in S:
        J = np.array(mask, dtype=bool)
        a = A[:, J]
        b = B[:, ~J]
        x, v, _ = channel(a)
        y, w, _ = channel(b)
        left[mask] = x
        right[mask] = y
        z, U = np.linalg.eigh(x-y)
        Q = U[:, z<0]
        P = Q@Q.T
        assert np.trace(P@x) <= channel(P@a)[1]+1.e-6
        assert np.trace((I-P)@y) <= channel((I-P)@b)[1]+1.e-6
        assert channel(A)[1] <= v+channel(A[:, ~J])[1]+1.e-6
        diff = np.trace(P@(x-y))
        assert diff**2 <= 2*np.sum((x-y)**2)+1.e-10
        pairs += 1
    assert np.allclose(sum(left.values()), sum(right.values()), atol=1.e-7)
    checks = 0
    for s in S:
        for i in range(3):
            if s[i]:
                continue
            t = list(s)
            t[i] = 1
            delta = left[tuple(t)]-left[s]
            assert np.linalg.eigvalsh(delta).min() >= -1.e-6
            assert np.trace(delta) <= log(2)+1.e-6
            checks += 1
    ep = .0001
    def obj(E):
        return sum(channel(E@A[:, np.array(m, bool)])[2]
                   +channel(np.linalg.solve(E.T, B[:, ~np.array(m, bool)]))[2]
                   for m in S)/len(S)
    for H in (I, np.diag([1., -1.]), np.array([[0., 1.], [1., 0.]])):
        assert abs(obj(I+ep*H)-obj(I-ep*H)) < 2.e-6*ep
        pert = (channel((I+ep*H)@A)[2]-channel((I-ep*H)@A)[2])/(2*ep)
        assert abs(pert-np.trace(H@channel(A)[0])) < 2.e-6
    return pairs, checks


if __name__ == "__main__":
    print("singular or rectangular comparisons", projections())
    print("adaptive masks, monotonicity edges", masks())
