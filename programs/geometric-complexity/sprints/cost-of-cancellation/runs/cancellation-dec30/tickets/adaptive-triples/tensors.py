"""Finite checks of partial traces and signed cut coordinates in compression.md."""

from itertools import combinations, permutations, product

import numpy as np


def signed(n):
    for order in permutations(range(n)):
        for signs in product((-1, 1), repeat=n):
            yield np.eye(n)[list(order)] * signs


def contraction(rng, out, size):
    m = rng.normal(size=(out, size))
    return m / np.linalg.norm(m, 2)


def check_leq(a, bound):
    assert np.linalg.eigvalsh(a)[-1] <= bound + 1e-10


def equal(a, b):
    np.testing.assert_allclose(a, b, atol=1e-11, rtol=1e-11)


def variances(t, rng):
    # Use different set sizes to catch transposed blocks.
    m, n, d = 3, 2, t**2
    h = max(m, n)
    all_p = list(signed(t))
    p = [all_p[rng.integers(len(all_p))] for _ in range(n)]
    eye = np.eye(t)
    b = contraction(rng, m * d, n * d).reshape(m, d, n, d).swapaxes(1, 2)
    rows = [sum(block @ np.kron(eye, u) for block, u in zip(row, p)) for row in b]
    check_leq(sum(r.T @ r for r in rows), h)
    ll = [np.vstack([block.T @ np.kron(eye, e[:, None])
                     for block in col for e in eye]) / np.sqrt(t)
          for col in b.swapaxes(0, 1)]
    check_leq(sum(l.T @ l for l in ll), h)
    assert all(np.linalg.norm(l, 'fro')**2 <= t + 1e-10 for l in ll)
    left = sum(np.einsum("ij,jk->ik", np.kron(np.eye(m * d), u.T), l) for u, l in zip(p, ll))
    second = sum(r @ r.T for r in rows)
    twirl = sum(np.kron(eye, u.T) @ second @ np.kron(eye, u)
                for u in all_p) / len(all_p)
    equal(twirl, np.kron(left.T @ left, eye))

    blocks = contraction(rng, m * n * d, d).reshape(m, n, d, d)
    rows = [sum(np.kron(eye, u.T) @ block for block, u in zip(row, p))
            for row in blocks]
    check_leq(sum(r.T @ r for r in rows), h)
    ll = [np.vstack([block.T @ np.kron(e[:, None], eye)
                     for block in col for e in eye]) / np.sqrt(t)
          for col in blocks.swapaxes(0, 1)]
    check_leq(sum(np.einsum("ij,kj->ik", l, l) for l in ll), h)
    assert sum(np.linalg.norm(l, 'fro')**2 for l in ll) <= t + 1e-10
    left = sum(l @ u for l, u in zip(ll, p))
    second = sum(r @ r.T for r in rows)
    twirl = sum(np.kron(u.T, eye) @ second @ np.kron(u, eye)
                for u in all_p) / len(all_p)
    equal(twirl, np.kron(eye, left.T @ left))


def cuts(t, h, extra, rng):
    all_p = list(signed(t))
    panels = [all_p[rng.integers(len(all_p))] for _ in range(h)]
    stacked = np.vstack(panels + [np.eye(t)[:extra]])
    edge = list(combinations(range(t), 2))
    large = list(combinations(range(len(stacked)), 2))
    basis = np.eye(t)
    s = np.column_stack([np.kron(basis[i], basis[j]) + np.kron(basis[j], basis[i])
                         for i, j in edge])
    u = np.vstack([np.kron(stacked[i], stacked[j]) @ s for i, j in large])
    sizes = [h + (i < extra) for i in range(t)]
    equal(u.T @ u, np.diag([sizes[i] * sizes[j] for i, j in edge]))
    for a, b in combinations(range(h), 2):
        rows = [large.index((a*t+i, b*t+j)) for i, j in product(range(t), repeat=2)]
        equal(u[rows], np.kron(panels[a], panels[b]) @ s)
    signs = stacked.sum(axis=1)
    shift = np.array([(1 - signs[i]*signs[j])/2 for i, j in large])
    for x in product((-1, 1), repeat=t):
        word = stacked @ x
        src = [(1 - x[i]*x[j])/2 for i, j in edge]
        dst = [(1 - word[i]*word[j])/2 for i, j in large]
        equal(u @ src + shift, dst)


if __name__ == "__main__":
    generator = np.random.default_rng(20261230)
    for size in (2, 3):
        for _ in range(12):
            variances(size, generator)
    for size in (3, 4):
        for count in (2, 3):
            for remainder in range(count):
                cuts(size, count, remainder, generator)
    print("24 pairs of conditional variances and 10 signed groupings passed")
