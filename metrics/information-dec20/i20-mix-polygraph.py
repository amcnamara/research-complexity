"""Deterministic finite controls for i20-mix-polygraph. No optimization over laws."""

from itertools import product

import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, atol=3e-11, rtol=3e-11)


def entropy(p):
    return -p @ np.log(p)


def merge(m, r, t, damping):
    # Balanced first signs, independent noise on the second signs.
    # The null mode is constant within matches. Partners are nonadjacent.
    pair = np.array(list(product((-1, 1), repeat=2)))
    letters = np.array(list(product((-1, 1), repeat=4)))
    p = (1 + r * pair.prod(axis=1)) / 4
    new = p - np.sign(r) * t * pair.prod(axis=1) / 4
    delta = -np.sign(r) * t * np.fliplr(np.eye(2))
    d = pair.T @ np.diag(p) @ pair
    e = -np.outer([1, r], [1, r]) / (m - 1)
    diag = np.kron(np.eye(m), d)
    sigma = diag + np.kron(np.ones((m, m)) - np.eye(m), e)
    f0 = np.kron(np.eye(m), delta)
    f1 = np.kron(np.kron(np.eye(m // 2), np.fliplr(np.eye(2))), -delta)
    s = (1 - damping) * (sigma + f0 + f1) + damping * (diag + f0)
    r12 = (1 - damping) * (e - delta)
    joint = np.kron(new, new) + np.einsum(
        "ia,ab,ib->i", letters[:, :2], r12, letters[:, 2:]
    ) / 16
    assert np.all(joint > 0)
    close(joint.sum(), 1)
    close(joint.reshape(4, 4).sum(axis=0), new)
    close(joint.reshape(4, 4).sum(axis=1), new)
    close(joint @ letters, np.zeros(4))
    close(letters.T @ np.diag(joint) @ letters, s[:4, :4])
    assert entropy(joint) - 2 * entropy(p) > t * abs(np.arctanh(r)) / 2
    assert np.linalg.eigvalsh(s)[0] > 0
    null = np.tile([1, 0], m)
    close(sigma @ null, 0)
    close((f0 + f1) @ null, 0)
    # Any skew inter-site block is allowed. Only damping affects score.
    a = np.random.default_rng(m).integers(-9, 10, size=s.shape)
    a = a + a.T
    for j in range(0, 2 * m, 4):
        a[j:j+4, j:j+4] = 0
    close(np.sum(a * (s - sigma)), -damping * np.sum(a * (sigma - diag)))


def negative_modes(m, count, r):
    # Independent balanced clouds with very large negative score modes.
    # Signs in each cloud are switched according to a deterministic pattern.
    signs = np.arange(m) % 3 - 1
    signs[signs == 0] = 1
    x = np.kron(signs, [1, 0])
    proj = np.kron(np.eye(count), np.outer(x, x) / m)
    first = np.diag(np.tile([1., 0.], m * count))
    k = (first - m * proj) / (2 * (m - 1) * count)
    h = proj / (2 * count)
    l = k + h
    d = np.kron(np.eye(m * count), [[1, r], [r, 1]])
    off = (np.eye(m) - np.outer(signs, signs)) / (m - 1)
    sigma = d + np.kron(np.kron(np.eye(count), off), np.outer([1, r], [1, r]))
    close(np.linalg.norm(k, ord="nuc"), 1)
    close(np.trace(k @ sigma), m / (2 * (m - 1)))
    close(h @ sigma, 0)
    close(np.trace(h), 0.5)
    close(l @ h, 0)
    close(np.linalg.norm(l - np.diag(l.diagonal()), ord="nuc"), 1 / m)
    eig, u = np.linalg.eigh(sigma)
    u = u[:, eig < (1 - abs(r)) / 2]
    assert u.shape[1] == count
    p0 = u @ u.T
    close(p0 @ h @ p0, h)
    close(p0, proj)
    for j in range(count):
        chosen = 2 * (m * j + np.flatnonzero(signs == 1))
        block = k[np.ix_(chosen, chosen)]
        assert np.count_nonzero(block) == len(chosen) * (len(chosen) - 1)
        assert len(chosen) >= m // 2


if __name__ == "__main__":
    merged = spectral = 0
    for rho in (-0.5, -0.25, 0.25, 0.5):
        for size, step, damp in product((64, 96, 128), (0.005, 0.01), (0.01, 0.1)):
            merge(size, rho, step, damp)
            merged += 1
        for size, count in product((8, 16, 32), (1, 2, 3)):
            negative_modes(size, count, rho)
            spectral += 1
    print(f"{merged} merged-site controls, {spectral} signed cloud spectra")
