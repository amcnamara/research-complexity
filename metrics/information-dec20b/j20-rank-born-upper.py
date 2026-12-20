"""Controls for (1)–(7). Run with python3.13 -B. Requires NumPy."""

from fractions import Fraction as F
from itertools import product
from math import comb, log

import numpy as np


def coefficients(k):
    c = [F(0), F(1, 2)]
    for d in range(2, k + 1):
        c.append(sum(c[i] * c[d - i] for i in range(1, d)) / 2)
    assert sum(c) <= 1
    return c


def exact():
    checks = 0
    for k in range(1, 21):
        c = coefficients(k)
        for j in range(17):
            s = F(j, 32)
            p = 1 - sum(x * s**i for i, x in enumerate(c))
            tail = sum(c[i] * c[jj] * s**(i + jj)
                       for i in range(1, k + 1) for jj in range(k - i + 1, k + 1))
            assert F(1, 2) <= p <= 1
            assert 0 <= p*p - (1-s) == tail <= F(1, 2**(k+1))
            checks += 1

    # Zero pivot suffix, shared column and a null column.
    b = [[F(int(i == j), 2) for j in range(3)] + [F(1, 2), F(0)] for i in range(3)]
    weights = [F(0), F(1, 2**1200), F(1, 16), F(1, 8), F(3, 16), F(1, 2), F(1)]
    cells, nrows, nzeros = set(), 0, 0
    for a in product(weights, repeat=3):
        if sum(a) == 0:
            continue
        j = a.index(max(a))
        t = [z / a[j] for z in a]
        top = [max((F(1, 2**i) for i in range(4) if z > F(1, 2**(i+1))),
                   default=F(0)) for z in t]
        cells.add((j, tuple(top)))
        assert sum(top) <= 2 * sum(t)
        assert sum(z for z, u in zip(t, top) if u == 0) <= F(3, 16)
        for col in zip(*b):
            scale = sum(z * y for z, y in zip(top, col))
            kept = sum(z * y for z, u, y in zip(t, top, col) if u > 0)
            assert 0 <= scale / 2 <= kept <= scale
            nzeros += int(scale == 0)
        nrows += 1
    assert len(cells) <= 3 * 5**2 and nzeros > nrows
    print("exact tails, rows, cells, zero scales:", checks, nrows, len(cells), nzeros)


def cell_matrix(left, right, levels, degree):
    """Rows of left already include the marginal. Rows of right sum to one."""
    c = list(map(float, coefficients(degree)))
    out = np.zeros((len(left), right.shape[1]))
    for row, a in enumerate(left):
        if not a.any():
            continue
        j = np.argmax(a)
        ratios = a / a[j]
        top = np.zeros_like(a)
        for i in reversed(range(levels)):
            top[ratios > 2.0**(-i-1)] = 2.0**(-i)
        scale = top @ right
        keep = (ratios * (top > 0)) @ right
        s = np.divide(scale - keep, scale, out=np.zeros_like(keep), where=scale > 0)
        assert s.min() >= -1e-14 and s.max() <= .5 + 1e-14
        out[row] = np.sqrt(a[j] * scale) * (1 - np.polynomial.polynomial.polyval(s, c))
    return out


def nested():
    # Use deliberately small L=2,K=1 to force compression on central cuts.
    n, r, levels, degree = 11, 2, 2, 1
    bound = r * (levels+1)**(r-1) * comb(degree+r-1, r-1)
    rng = np.random.default_rng(91283)
    x = rng.uniform(.05, .95, (r, n))

    def rows(lo, hi):
        y = np.ones((r, 1))
        for z in x[:, lo:hi].T:
            y = np.stack([y*z[:, None], y*(1-z[:, None])], axis=2).reshape(r, -1)
        return y

    p = rows(0, n).mean(axis=0)
    root = np.sqrt(p)
    basis = np.ones((1, 1))
    budget, nonnested, projected = 0., 0, root
    marginals = []
    for t in range(1, n):
        left = rows(0, t).T / r
        right = rows(t, n)
        # Consecutive fits disagree on their first-letter marginal.
        left *= .9999
        left[(t % 2) << (t-1), t % 2] += .0001
        fit = left @ right
        marginals.append(fit[:len(left)//2].sum())
        assert abs(fit.sum()-1) < 1e-12
        approx = cell_matrix(left, right, levels, degree)
        assert np.linalg.norm(approx-np.sqrt(fit)) <= np.sqrt(r*2.**-levels)+2*2.**-degree
        v, sigma, _ = np.linalg.svd(approx, full_matrices=False)
        v = v[:, sigma > 1e-11]
        assert v.shape[1] <= bound
        full = root.reshape(fit.shape)
        budget += np.linalg.norm(full - v @ (v.T @ full))**2
        old = np.kron(basis, np.eye(2))
        restricted = old.T @ v
        nonnested += int(np.linalg.norm(v - old @ restricted) > 1e-6)
        z, singular, _ = np.linalg.svd(restricted, full_matrices=False)
        basis = old @ z[:, singular > 1e-11]
        projected = (basis @ (basis.T @ full)).ravel()
        assert np.linalg.norm(root - projected)**2 <= budget + 1e-10
    assert nonnested and np.ptp(marginals) > .00009
    phi = projected / np.linalg.norm(projected)
    tv = abs(p - phi**2).sum()/2
    assert 1e-8 < tv <= np.linalg.norm(root - projected) + 1e-11
    ranks = [np.linalg.matrix_rank(phi.reshape(2**t, -1), tol=1e-10) for t in range(1, n)]
    assert max(ranks) <= bound
    print("cuts, incompatible spaces, max rank, bound, TV:", n-1, nonnested, max(ranks), bound, tv)


def entropy():
    # Perfect correlation with a rare atom. Force an exact sign cancellation
    # halfway through the shift interval. Formula (7) must charge the rare atom.
    count = 0
    for k in range(6, 501, 2):
        m = 2.**-k
        p = np.array([1-m, m])
        eta = 2*np.sqrt(m)
        g = np.diag(np.sqrt(p))
        g[1, 1] = -eta*m/2
        assert np.linalg.norm(g - np.diag(np.sqrt(p))) <= eta
        assert m*log(1/m) <= 2*m*log(2/m)
        assert sum(p * (1/p)) == 2
        prod = np.sqrt(np.outer(p, p))
        assert (g + eta/2*prod)[1, 1] == 0
        h = g + eta/4*prod
        # Take logs before squaring to avoid underflow.
        kl = p @ (np.log(p) - 2*np.log(abs(np.diag(h)))) + log((h*h).sum())
        assert kl <= 6*eta + m*(2*log(2/m)+2*log(1/eta)+4)
        count += 1
    print("singular offset tests:", count)


if __name__ == "__main__":
    exact()
    nested()
    entropy()
