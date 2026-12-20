"""Skew pair tables, concentrated exact null modes and fixed gaps. NumPy + Decimal."""
from decimal import Decimal as D, getcontext
import numpy as np


def entropy(row):
    return -sum(x*x.ln() for x in row)


def close_gap(sign, bits):
    r = D(sign)/3
    p = [(4+2*r)/9, (2-2*r)/9, (2-2*r)/9, (1+2*r)/9]
    j = (p[0]*p[3]/(p[1]*p[2])).ln()/4
    gap = abs(j)/(2**bits)
    cap = abs(j)-gap
    t = gap*min(p)/8
    shifted = [x-sign*k*t/4 for x, k in zip(p, [1, -1, -1, 1])]
    gain = entropy(shifted)-entropy(p)
    assert (cap+3*gap/4)*t < gain < abs(j)*t
    return (gain-cap*t)/(t*gap)


def root(A, power):
    d, U = np.linalg.eigh(A)
    assert min(d) > 0
    return (U*d**power) @ U.T


def case(sign, size):
    # Condition the driver signs in each class to exactly 2/3 positive.
    # The driver is x at some sites and y elsewhere. The other sign has
    # conditional mean 1/3+r*(driver-1/3) and is drawn independently.
    r, t = sign/3, .017
    sizes = [3*size*size, 3*size]
    n = sum(sizes)
    var = 8/9
    D0 = var*np.array([[1., r], [r, 1.]])
    D1 = D0 - sign*t*np.array([[0., 1.], [1., 0.]])
    sigma = np.kron(np.eye(n), D0)
    U = np.zeros((2*n, 2))
    cells = []
    for j, length in enumerate(sizes):
        idx = np.arange(sum(sizes[:j]), sum(sizes[:j+1]))
        flip = ((idx % 3 == 0) ^ bool(j)).astype(int)
        U[2*idx+flip, j] = 1/np.sqrt(length)
        cells.extend([idx[flip == k] for k in (0, 1)])
        for i in idx:
            for k in idx[idx != i]:
                u = [r, 1.] if U[2*i+1, j] else [1., r]
                v = [r, 1.] if U[2*k+1, j] else [1., r]
                sigma[2*i:2*i+2, 2*k:2*k+2] = -var*np.outer(u, v)/(length-1)
    assert np.max(abs(sigma @ U)) < 1e-12
    assert not np.allclose(sigma[:2, 2:4], sigma[:2, 2:4].T)
    assert np.linalg.eigvalsh(sigma)[2] > 0.45

    def adjustment(groups):
        f = np.zeros((n, n))
        for group in groups:
            k = len(group)
            f[np.ix_(group, group)] = (k*np.eye(k)-1)/(k-1)
        return np.kron(f, D1-D0)

    assert np.linalg.norm(adjustment(cells) @ U) < 1e-12
    # Deliberately spoil the grouping including a high leverage block.
    cells[0][0], cells[3][0] = cells[3][0], cells[0][0]
    F = adjustment(cells)
    P = np.eye(2*n)-U @ U.T
    raw = sigma+F
    adjusted = sigma+P @ F @ P
    assert np.linalg.norm(adjusted-raw) <= 2*np.linalg.norm(F @ U)+1e-12
    assert np.linalg.eigvalsh(adjusted)[0] > -1e-11
    normalize = np.zeros_like(sigma)
    for i in range(n):
        z = slice(2*i, 2*i+2)
        normalize[z, z] = root(D1, .5) @ root(adjusted[z, z], -.5)
    S = normalize @ adjusted @ normalize.T
    W = np.kron(np.eye(n), root(D1, -.5))
    T = W @ S @ W.T
    assert np.linalg.eigvalsh(T)[0] > -1e-11
    for i in range(n):
        z = slice(2*i, 2*i+2)
        assert np.allclose(T[z, z], np.eye(2), atol=1e-12, rtol=0)
    return np.linalg.eigvalsh(raw)[0], np.linalg.norm(S-raw)


if __name__ == "__main__":
    getcontext().prec = 110
    for sign in (-1, 1):
        checks = [case(sign, k) for k in (3, 5, 7)]
        assert any(v < -1e-6 for v, _ in checks)
        print("sign", sign, "minimum raw eigenvalue, Frobenius repair", checks)
        gaps = [close_gap(sign, k) for k in (1, 10, 30, 70, 128)]
        print("minimum normalized gain", float(min(gaps)))
