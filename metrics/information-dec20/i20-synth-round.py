"""Projection, independent mutation and correction checks. Python 3.13 + NumPy."""
from fractions import Fraction as F
from itertools import product
from math import comb

import numpy as np


def clip(x, a):
    """Identity through a/2, constant from 3a/2, with Lipschitz derivative."""
    if x < 0:
        return -clip(-x, a)
    if x <= a/2:
        return x
    if x >= 3*a/2:
        return a
    return x - (x-a/2)**2/(2*a)


def exchangeable(n, delta):
    # Removed projection 11'/n. Condition on sum and count ordered pairs.
    a = delta / (1 - delta)
    off = tail = F(0)
    for k in range(n + 1):
        weight = F(comb(n, k), 2**n)
        s = F(2*k-n, n)
        g = clip(s, a)
        positive = (1-delta)*(1-g)
        negative = (1-delta)*(-1-g)
        assert -1 <= negative <= positive <= 1
        total = k * positive + (n-k) * negative
        diag = k * positive**2 + (n-k) * negative**2
        off += weight * (total**2-diag)/(n*(n-1))
        tail += weight * (s-g)**2
    assert off == (1-delta)**2 * (tail - F(1, n))
    target = -(1-delta)**3/n
    residual = (target - (1-delta)*off)/delta
    assert residual < 0 and 2*(n-1)*abs(residual) < 1
    # Equivalent exact repair for the even symmetric case: balanced signs
    # with probability w and independent signs otherwise.
    w = -(n-1)*residual
    assert n % 2 == 0 and 0 < w < 1
    assert (1-delta)*off + delta*w*F(-1, n-1) == target
    print(f"n={n}, delta={delta}, balanced weight in repair {float(w):.6g}")


def block_test():
    n, q = 5, 3
    d = q-1
    p = np.array([.2, .3, .5])
    # Centered indicators, then whitening
    w = np.eye(q)[:, :d] - p[:d]
    w = w @ np.linalg.inv(np.linalg.cholesky(w.T @ (p[:, None]*w))).T
    assert np.allclose(p @ w, 0) and np.allclose(w.T @ (p[:, None]*w), np.eye(d))
    rng = np.random.default_rng(81)
    basis = np.linalg.qr(rng.normal(size=(n*d, 2)))[0]
    P = .02 * basis @ basis.T
    T = np.linalg.matrix_power(np.eye(n*d)-P, 2)
    delta, c = .4, .3
    rows = np.array(list(product(range(q), repeat=n)))
    masses = p[rows].prod(axis=1)
    X = w[rows].reshape(len(rows), n*d)
    G = np.vectorize(clip)(X @ P, c*delta/2)
    G -= masses @ G
    refresh = p * (1 - (1-delta)/delta * G.reshape(-1, n, d) @ w.T)
    assert refresh.min() > 0 and np.allclose(refresh.sum(axis=2), 1)
    kernel = (1-delta)*np.eye(q)[rows] + delta*refresh
    assert np.allclose(np.einsum('i,ijk->jk', masses, kernel), p)
    mean = (kernel @ w).reshape(len(rows), n*d)
    assert np.allclose(mean, (1-delta)*(X-G))
    cov = mean.T @ (masses[:, None]*mean)
    mask = np.kron(1-np.eye(n), np.ones((d,d)))
    E = rng.normal(size=T.shape)
    target = mask*((1-delta)**3*T + .0001*(E+E.T))
    R = (target-(1-delta)*mask*cov)/(delta*c*c)
    assert np.linalg.norm(R, 2) < .25
    gauss = np.eye(n*d)+np.sin(np.pi/2*R)
    assert np.linalg.eigvalsh(gauss)[0] > 0
    signs = np.array(list(product([-1,1], repeat=d)))
    assert np.min(p * (1+c*signs @ w.T)) > 0
    repaired = (1-delta)*cov + delta*c*c*2/np.pi*np.arcsin(gauss)
    assert np.max(np.abs(mask*repaired-target)) < 1e-13
    print("243 ternary words, two whitened coordinates per site, inverse sine covariance verified.")


if __name__ == '__main__':
    for size, loss in [(128, F(1, 4)), (512, F(1, 8)), (2048, F(1, 16))]:
        exchangeable(size, loss)
    block_test()
