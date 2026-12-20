"""Numerical controls for the heat, conditional gradient and resolvent identities."""
from itertools import product

import numpy as np


def rows():
    plane = np.array([[1, 1], [-1, 1], [0, -2]]) / np.sqrt([2., 6.])
    return np.array([np.r_[plane[r], plane[(r+s) % 3]]
                     for s in range(2) for r in range(3)])


def gradient(rng):
    phi = rows()
    B = phi[1:]-phi[0]
    assert np.linalg.matrix_rank(B) == 4
    right = np.linalg.pinv(B.T)
    pairs = np.array(list(product(range(6), repeat=2)))
    z = phi[pairs].reshape(-1, 8)
    # A fixed affine report of the number of first-row letters.
    count = (pairs % 3 == 0).sum(1)
    trials = singular = 0
    for _ in range(12):
        H = rng.normal(size=(16, 16)) / 9
        H += H.T.copy()
        h = rng.normal(size=16)/3
        l, V = np.linalg.eigh(H)
        N = np.sqrt(np.maximum(0, -l))[:, None] * V.T
        M = np.sqrt(np.maximum(0, l))[:, None] * V.T
        u = rng.normal(size=16)
        r = rng.normal(size=16)/5
        w = np.exp(z @ (h+M.T @ u)[8:] - ((r+z @ N[:, 8:].T)**2).sum(1))
        for a in range(3):
            keep = count == a
            p = w*keep
            p /= sum(p)
            for i in range(2):
                pp = p[None, :]*(pairs[:, i] == np.arange(6)[:, None])
                ps = pp.sum(1)
                if np.any(ps == 0):
                    singular += 1
                    continue
                post = pp / ps[:, None]
                m = post @ z
                future_gain = (ps @ ((m-p@z)**2))
                assert np.allclose(future_gain, ps @ (m*m)-(p@z)**2)
                delta = (m[1:]-m[0]).T @ right
                assert np.allclose(delta[4*i:4*i+4], np.eye(4))
                grad = H[:8, 8:] @ delta
                prev = None
                for x in z[keep]:
                    v = 2*(N[:, :8] @ x-r)
                    full = np.c_[np.broadcast_to(x, z.shape), z]
                    score = full @ h + ((full@H)*full).sum(1)/2
                    term = score-((u-full@M.T)**2+(v-full@N.T)**2).sum(1)/2
                    check = np.exp(term-max(term))*keep
                    assert np.allclose(check/check.sum(), p)
                    val = post@score
                    contrast = (val[1:]-val[0]) @ right
                    if prev is not None:
                        y, old = prev
                        assert np.allclose(contrast-old, (x-y) @ grad)
                        trials += 1
                    prev = x, contrast
    return trials, singular


def resolvent(rng):
    checks = 0
    for n in (3, 5, 10):
        I = np.eye(4*n)
        for t in (0., 1., 100.):
            for _ in range(4):
                J = rng.normal(size=I.shape)/6
                J += J.T.copy()
                u = rng.normal(size=(4*n, 2))
                J += t * (u * [1., -1.]) @ u.T
                B = np.linalg.inv(I + 1j*J)
                same = np.repeat(np.arange(n), 4)
                C = B*(same[:, None] == same[None, :])
                full = np.linalg.inv(B)
                di = np.linalg.inv(C)
                assert np.allclose(full-di, full@(C-B)@di)
                h = np.linalg.eigvalsh(C.real)
                assert np.min(h) > 0
                for a in (0., 1., 3.):
                    L = np.maximum(-np.log(h)-a, 0).sum()
                    R = np.maximum(np.log1p(np.linalg.eigvalsh(J)**2)-a, 0).sum()
                    assert L <= R + 1e-6
                for _ in range(15):
                    mask = np.repeat(rng.integers(0, 2, size=n), 4)
                    P = np.diag(mask)
                    assert np.allclose(B@P-P@B, 1j*B@(P@J-J@P)@B)
                    checks += 1
    return checks


if __name__ == "__main__":
    rng = np.random.default_rng(1975)
    print("gradients and excluded singular sections", gradient(rng))
    print("resolvent cuts", resolvent(rng))
