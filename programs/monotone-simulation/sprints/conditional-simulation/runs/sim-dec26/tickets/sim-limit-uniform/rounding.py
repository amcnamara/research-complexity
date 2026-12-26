"""Check the fractional-to-integral step of rounding.md after support reduction.
Uses probability norms on columns, ordinary Euclidean norms on coefficients.
"""
from math import sqrt
import numpy as np

rng = np.random.default_rng(6251)
tol = 1e-7


def freeze(rows, counts, old, variation):
    n, w = rows.shape
    k = n // 8
    bins = np.array_split(np.arange(w), k)
    means = np.stack([rows[:, block].mean(axis=1) for block in bins])
    resid = (rows - np.repeat(means.T, [len(b) for b in bins], axis=1))/sqrt(w)
    _, sv, v = np.linalg.svd(resid.T, full_matrices=False)
    assert sv[k]**2 * n <= 512*variation + tol
    a = np.vstack([np.ones(n), means, v[:k], rows @ old])
    x = counts.copy()
    while True:
        active, = np.where((x > 1e-10) & (x < 1-1e-10))
        if len(active) <= 2*k+2:
            break
        _, _, vt = np.linalg.svd(a[:, active], full_matrices=True)
        d = vt[-1]
        up, dn = d > 1e-12, d < -1e-12
        assert up.any() and dn.any()
        t = min(((1-x[active[up]])/d[up]).min(), (-x[active[dn]]/d[dn]).min())
        x[active] += t*d
    x[x < 1e-10] = 0
    x[x > 1-1e-10] = 1
    d = x-counts
    assert len(active)*2 <= n and np.linalg.norm(a @ d) <= tol
    change = d @ rows / sqrt(w)
    assert abs(change @ old) <= tol
    assert change @ change <= sv[k]**2 * (d @ d) + tol
    return x, change


def check(rows, p, m):
    n, w = rows.shape
    assert n <= min(m, w+1)
    variation = max(1, np.max(np.abs(np.diff(rows, axis=1)).sum(axis=1)))
    z = m*p/p.sum()
    base = np.floor(z+1e-12)
    x = z-base
    x[x < 1e-10] = 0
    e = np.zeros(w)
    stages = swaps = 0
    while True:
        active, = np.where((x > 0) & (x < 1))
        if len(active) <= 16 * variation:
            break
        x[active], step = freeze(rows[active], x[active], e, variation)
        e += step
        stages += 1
        assert e @ e <= stages * 512 * variation + tol
    while True:
        active, = np.where((x > 0) & (x < 1))
        if len(active) < 2:
            break
        i, j = active[:2]
        y = (rows[i]-rows[j])/sqrt(w)
        before = e @ e + x @ (1-x)
        if e @ y + x[j]-x[i] <= 0:
            t = min(1-x[i], x[j])
        else:
            t = max(-x[i], x[j]-1)
        e += t*y
        x[i] += t
        x[j] -= t
        x[x < 1e-10] = 0
        x[x > 1-1e-10] = 1
        assert e @ e + x @ (1-x) <= before + tol
        swaps += 1
    assert np.linalg.norm(x-np.rint(x)) < tol
    integer = base + np.rint(x)
    assert integer.sum() == m and integer.min() >= 0
    actual = (integer-z) @ rows / sqrt(w)
    assert np.linalg.norm(actual-e) <= tol
    assert actual @ actual <= (512*stages+4)*variation + tol
    return np.array([1, stages, swaps, int(stages >= 2)])


if __name__ == "__main__":
    ans = np.zeros(4, dtype=int)
    for n in (4, 16, 17, 24, 33, 64, 96, 129):
        for w in (n-1, 2*n+3):
            binary = rng.integers(0, 2, size=(n, w))
            mono = (np.arange(w) >= rng.integers(w, size=(n, 1))).astype(float)
            strips = np.concatenate([np.sort(b, axis=1) for b in
                                     np.array_split(binary, 2, axis=1)], axis=1)
            for mat in (mono, strips, np.cumsum(binary, axis=1)/w, binary.astype(float)):
                for m in (n, 3*n+1, 11*n):
                    for p in (rng.random(n), np.r_[n-1, np.ones(n-1)]):
                        ans += check(mat, p, m)
    print("mixtures, partial stages, final swaps, multistage cases:", *ans)
