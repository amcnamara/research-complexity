"""Finite tests for the growing-budget extension of i20-mix-polygraph."""

from itertools import combinations, product
import numpy as np


def rounding(m, rank, mesh, rng):
    # Each atom has at least four places, but leverage varies by atom.
    patterns = 4 * rank
    lengths = 4 + 2 * rng.multinomial((m - 4 * patterns) // 2,
                                     np.full(patterns, 1 / patterns))
    rows = np.repeat(rng.normal(size=(patterns, 2, rank)), lengths, axis=0)
    u, _ = np.linalg.qr(rows.reshape(2 * m, rank))
    z = np.sqrt(m) * u / mesh
    rounded = np.floor(z + rng.random(z.shape)) * mesh / np.sqrt(m)
    assert np.linalg.norm(u - rounded, 2) <= 2 * mesh
    cells = {}
    for j, row in enumerate(rounded.reshape(m, -1)):
        cells.setdefault(tuple(row), []).append(j)
    f = np.zeros((2 * m, 2 * m))
    delta = np.array([[0., .01], [.01, 0.]])
    pairs = 0
    for cell in cells.values():
        for i, j in zip(cell[::2], cell[1::2]):
            pairs += 1
            for a, b in product((i, j), repeat=2):
                f[2*a:2*a+2, 2*b:2*b+2] = delta * (1 if a == b else -1)
    np.testing.assert_allclose(f @ rounded, 0., atol=1e-14)
    # Compare low-mode projection against unprojected compensation.
    temp = f @ u
    err = temp @ u.T + u @ temp.T - (u @ (u.T @ temp)) @ u.T
    assert np.linalg.norm(err, "fro") <= 8 * .01 * mesh * np.sqrt(rank)
    assert np.linalg.norm(temp, 2) <= 4 * .01 * mesh
    return pairs


def shell(a):
    # Set membership on 4a-1 positions plus one fixed sign.
    d = 4*a
    subsets = list(combinations(range(d-1), 2*a-1))
    incidence = np.zeros((len(subsets), d), dtype=np.int32)
    for i, item in enumerate(subsets):
        incidence[i, list(item)] = 1
    signs = 2*incidence-1
    forbidden = signs @ signs.T == 0
    intersects = incidence @ incidence.T
    assert np.array_equal(forbidden, intersects == a-1)
    np.fill_diagonal(intersects, 0)
    assert np.array_equal(forbidden, intersects % a == a-1)
    return len(subsets) * (len(subsets)-1) // 2


def repair(n, d, rng):
    rows = rng.normal(size=(n, d))
    rows /= np.linalg.norm(rows, axis=1)[:, None]
    g = rows @ rows.T
    forbidden = abs(g) < .25
    loss = (g * forbidden) ** 2
    new = g**2 + np.diag(loss.sum(axis=0)) - loss
    scales = np.sqrt(new.diagonal())
    h = new / np.outer(scales, scales)
    assert np.all(h[forbidden] == 0)
    np.testing.assert_allclose(h.diagonal(), 1)
    eig = np.linalg.eigvalsh(h)
    assert eig[0] > -1e-10
    cost = np.log1p(eig).sum()
    before = np.log1p(np.linalg.eigvalsh(g**2)).sum()
    assert cost <= before + loss.sum() + 1e-9
    l = np.log1p(np.linalg.eigvalsh(g)).sum()
    assert before <= 4*l**2/np.log1p(l) + 1e-9
    return np.count_nonzero(forbidden) // 2


if __name__ == "__main__":
    random = np.random.default_rng(80003772)
    print("matched pairs", sum(rounding(256, k, eta, random)
                              for k, eta in product(range(1, 8), (.13, .31, .7))))
    print("shell pairs", sum(shell(a) for a in (2, 3)))
    print("forbidden zeros", sum(repair(n, d, random)
                                 for n, d in product((32, 64, 128), range(2, 14))))
