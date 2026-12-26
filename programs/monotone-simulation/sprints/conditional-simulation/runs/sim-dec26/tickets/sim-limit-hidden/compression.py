"""Finite numerical checks of compression.md. Run with Python 3.13 and NumPy."""
from math import sqrt

import numpy as np

rng = np.random.default_rng(44171)
tol = 1e-8


def endpoint(a, x, top):
    """Walk a light-coordinate box, preserving a @ x, to a face of low dimension."""
    x = x.copy()
    moves = 0
    while True:
        active, = np.where((x > 1e-12) & (x < top - 1e-12))
        if len(active) <= len(a):
            return x, moves
        _, _, vh = np.linalg.svd(a[:, active], full_matrices=True)
        v = vh[-1]
        assert np.linalg.norm(a[:, active] @ v) < tol
        up = v > 1e-12
        dn = v < -1e-12
        assert up.any() and dn.any()
        t = min(((top - x[active[up]]) / v[up]).min(),
                (-x[active[dn]] / v[dn]).min())
        x[active] += t * v
        x[np.abs(x) < 1e-12] = 0
        moves += 1


def compress(rows, mass, m):
    n, w = rows.shape
    assert n <= w + 1 and m >= 16
    target = mass @ rows
    tv = max(1, np.abs(np.diff(rows, axis=1)).sum(axis=1).max())
    steps = moves = frozen = 0
    cost = 0.
    while (n := len(rows)) > m:
        k = n // 8
        cap = 4 / n
        bins = np.array_split(np.arange(w), k)
        means = np.stack([rows[:, b].mean(axis=1) for b in bins], axis=0)
        err = (rows - np.repeat(means.T, list(map(len, bins)), axis=1)) / sqrt(w)
        assert np.max(np.sum(err**2, axis=1)) <= 2 * tv / k + tol
        _, sv, vh = np.linalg.svd(err.T, full_matrices=False)
        assert sv[k]**2 <= 2 * tv * n / k**2 + tol
        a = np.vstack([np.ones(n), means, vh[:k]])
        y, count = endpoint(a, mass, cap)
        d = y - mass
        assert np.all(d[mass >= cap] == 0)
        frozen += np.sum(mass >= cap)
        assert np.linalg.norm(a @ d) < tol and y.min() >= -tol
        assert d @ d <= 8 / n + tol
        assert np.linalg.norm(d @ rows / sqrt(w) - d @ err) < tol
        assert np.linalg.norm(d @ err) <= sv[k] * np.linalg.norm(d) + tol
        live = y > 0
        assert live.sum() <= n * .75
        steps += 1
        moves += count
        cost += 1 / n
        mass, rows = y[live], rows[live]
    distance = np.linalg.norm(target - mass @ rows) / sqrt(w)
    assert cost <= 4 / m and distance <= 64 * cost * sqrt(tv) + tol
    return 1, steps, moves, frozen


def main():
    total = np.zeros(4, dtype=int)
    for n in (17, 24, 31, 32, 49, 66, 97, 128):
        for w in (n - 1, n + 3, 3 * n + 2):
            steps = (np.arange(w) >= rng.integers(0, w, (n, 1))).astype(float)
            phases = np.concatenate([rng.integers(0, 2, (n, 1)) for _ in range(w)],
                                    axis=1).astype(float)
            for rows in (steps, phases, np.ones_like(phases), rng.random((n, w)),
                         np.cumsum(phases, axis=1)/w):
                for x in (np.ones(n), rng.exponential(size=n),
                          np.r_[n, np.ones(n - 1)], 1 / np.arange(1., n + 1)**2):
                    for m in {16, n-1, max(16, n//3)}:
                        total += compress(rows, x/x.sum(), m)
    print("cases, steps, endpoint moves, fixed heavy entries:", *total)


if __name__ == "__main__":
    main()
