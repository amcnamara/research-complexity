"""Finite checks for the varying-precision phase obstruction.

Run with python3.13 -B. NumPy is used for small numerical controls.
"""

from fractions import Fraction as F
from itertools import combinations, product

import numpy as np

rng = np.random.default_rng(20261220)


def plane(i, j, x):
    c, s = np.cos(x), np.sin(x)
    a = np.eye(4)
    a[i, i] = a[j, j] = c
    a[i, j], a[j, i] = -s, s
    return a


def frame(bits):
    a = np.eye(4)
    for bit, (i, j, period) in zip(bits,
                                  [(i, i+1, 2 if i == 2 else 1)
                                   for k in range(3) for i in reversed(range(k, 3))],
                                  strict=True):
        a = a @ plane(i, j, np.pi*period*(bit+.5)/2)
    return a


def binary():
    # All words at b=1 and T=1. Columns of the vector-root flattenings
    # include the terminal component flag.
    g = np.stack([frame(bits) for bits in product([0, 1], repeat=6)])
    assert np.max(abs(g @ g.transpose(0, 2, 1)-np.eye(4))) < 1e-14
    x = g[:, :, 0]
    y = np.einsum("aij,bj->abi", g, x)
    root = (x[:, None, None, :] - y[None, :, :, :])/np.sqrt(2)
    density = 1-np.einsum("xi,abi->xab", x, y)
    assert abs(density.mean()-1) < 1e-14
    assert np.max(abs(np.sum(root**2, axis=-1)-density)) < 1e-14
    ranks = []
    for t in range(1, 18):
        a = root.reshape(2**t, -1)
        if a.shape[0] > a.shape[1]:
            a = a.T
        gram = a @ a.T / a.size
        ranks.append(np.linalg.matrix_rank(gram, hermitian=True, tol=1e-11))
    assert max(ranks) <= 32
    print("binary words, cuts, maximum flag-root rank:", density.size, len(ranks), max(ranks))


def transfers():
    # Signed-permutation irreducible orthogonal action, degree-one analog of (6).
    group = []
    from itertools import permutations
    for perm in permutations(range(4)):
        for signs in product([-1, 1], repeat=4):
            g = np.eye(4)[list(perm)] * np.array(signs)
            if np.linalg.det(g) > 0:
                group.append(g)
    g = np.stack(group)
    u = g.reshape(len(g), 16)
    assert np.array_equal(u.T @ u, len(g)//4 * np.eye(16))
    d = np.exp(2j*np.pi*rng.random((len(g), 2, 2)))
    m = np.stack([np.kron(a, a.conj()) for a in d])
    b = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
    endpoint = np.array([1, 0, 0, 0])
    # Compare Fourier update to direct evaluation on the group orbit.
    op = sum(np.kron(mj, gj) for mj, gj in zip(m, g))/len(g)
    assert np.linalg.norm(op) <= 4/2 + 1e-12
    for y in g @ endpoint:
        by_action = (op @ b.ravel()).reshape(4, 4) @ y
        direct = sum(mj @ b @ gj.T @ y for mj, gj in zip(m, g))/len(g)
        assert np.max(abs(by_action-direct)) < 1e-12
    print("harmonic finite control, group size:", len(g))


def moments():
    # Independent complex samples with a singular covariance and one tiny weight.
    worst = 0.
    for j in range(1, 49):
        b = rng.normal(size=(8, 4)) + 1j*rng.normal(size=(8, 4))
        b[:, 3] = 1j*b[:, 1]
        p = np.ones(8)
        p[0] = 2.**(-j)
        p /= p.sum()
        outer = np.einsum("ai,aj->aij", b, b.conj())
        s = sum(pj*o for pj, o in zip(p, outer))
        h = sum(pj*np.kron(o, o) for pj, o in zip(p, outer))
        w = np.linalg.inv(s + .1*np.eye(4))
        leverage = np.einsum("ai,ij,aj->a", b.conj(), w, b).real
        assert p @ leverage <= 4 + 1e-12
        weighted = sum(t*u*o for t, u, o in zip(p, leverage, outer))
        via_fourth = np.einsum("ikjl,lk->ij", h.reshape((4,)*4), w)
        worst = max(worst, np.linalg.norm(weighted-via_fourth))
        d = rng.normal(size=4) + 1j*rng.normal(size=4)
        mag = abs(b @ d.conj())**2
        assert np.all(mag <= leverage * np.vdot(d, (s+.1*np.eye(4)) @ d).real + 1e-10)
    assert worst < 1e-10
    print("weighted fourth-moment tests, maximum residual:", j, worst)


def ridge():
    # Smooth rank-one covariance A(t)=(1,t)(1,t)^T. Probe a=(0,1)
    # is blind at t=0. Verify (10) exactly and stress small ridge.
    for k in range(1, 257):
        lam = F(1, 2**k)
        d = 1/(1+lam)
        residual = (1-d)**2
        # R(t)=lam A(t)/(1+t²+lam). Its (2,2) second derivative /2:
        curvature = lam/(1+lam)
        assert residual == curvature - lam*d*d
    # Any six real probes on one complex scalar have a positive error.
    # Max absolute squared error < 1/10 would force diagonal > .4 and
    # each off diagonal < .2, hence strictly positive definite.
    z = rng.normal(size=(4096, 3)) + 1j*rng.normal(size=(4096, 3))
    z /= np.sqrt(2)*abs(z)
    err = np.stack([abs(abs(z[:, i]+z[:, j])**2/2-.5)
                    for i, j in combinations(range(3), 2)], axis=1)
    assert np.min(np.max(err, axis=1)) >= .1
    print("exact ridge, complex direction tests:", k, len(z))


def budgets():
    t, c, l = 100000, 2000000, 10
    assert 4*t + 2 + l*(2-t) < -510000
    assert 2*t+2+1000 < 202000
    assert 202000+300000+1-c < -99000
    assert 5000+284-30000 < 0
    assert 2+13+10-39 < 0 and 2+13-70+41 < 0
    assert 568+100-30000 < 0
    print("power budgets passed")


if __name__ == "__main__":
    binary()
    transfers()
    moments()
    ridge()
    budgets()
