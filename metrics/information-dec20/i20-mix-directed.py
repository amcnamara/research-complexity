"""Directed visible pair comparisons. Numpy products, plus exact tensor identities."""
from itertools import product
import numpy as np

rng = np.random.default_rng(13107321)


def ordered(n):
    bits = np.array(list(product([0, 1], repeat=n)))
    X = 2*bits-1
    W = rng.normal(size=(3, n, n))
    logq = X @ np.triu(W[0], 1) @ X.T
    logq += (X @ W[1]*X).sum(axis=1)[:, None]
    logq += (X @ W[2]*X).sum(axis=1)[None, :]
    Q = np.exp(logq-logq.max())
    Q /= Q.sum()
    p = rng.uniform(.02, 1., (2, 2))
    p /= p.sum()
    P = np.prod(p[bits[:, None, :], bits[None, :, :]], axis=2)
    r = p[1, :]/p.sum(axis=0)
    rho = (p/p.sum(axis=1)[:, None]).min()
    w = 1/(1-(r[1]-r[0])**2/8)
    errors = np.zeros_like(P, dtype=int)
    for i in range(n):
        pred = np.empty_like(P)
        size = 2**(n-i)
        for start in range(0, len(bits), size):
            J = Q[start:start+size]
            row = J[size//2:].sum(axis=0)/J.sum(axis=0)
            table = row.reshape(2**(i+1), -1)
            assert abs(table-table[0]).max() < 1.e-10
            pred[start:start+size] = np.tile(table[0], 2**(i+1))
        guess = abs(pred-r[1]) < abs(pred-r[0])
        errors += (guess != bits[:, i])
    root = np.sqrt(P*Q)
    up = np.sum(root * w**errors)
    down = np.sum(P * w**(-2*errors))
    assert up <= 1+1.e-12
    assert down <= (1-rho*(1-w**-2))**n + 1.e-12
    assert root.sum()**4 <= up**2 * down + 1.e-12


def tensor():
    A = np.array([[1, -1, 0], [0, 1, -1], [-1, 0, 1]])
    U = A[:, :2]
    V = np.array([[1, 0], [0, 1], [-1, -1]])
    D, L, R = np.ones((3, 1, 1), dtype=int)
    for k in range(1, 7):
        D, L, R = np.kron(D, A), np.kron(L, U), np.kron(R, V)
        n = len(D)
        assert np.array_equal(L @ R.T, D)
        assert np.array_equal(D*D.T, np.eye(n))
        words = np.array(list(product(range(3), repeat=k)))
        i, j = np.nonzero(D-np.eye(n))
        diff = np.argmax(words[i] != words[j], axis=1)
        assert np.all((words[j, diff]-words[i, diff]) % 3 == 1)
        if k <= 2:
            X = np.array(list(product([-1, 1], repeat=n)))
            report = X@L
            restored = report @ (X@R).T - X @ (D-np.eye(n, dtype=int)) @ X.T
            assert np.array_equal(restored, X@X.T)
            print("n, reports, word pairs", n, len(np.unique(report, axis=0)), len(X)**2)


if __name__ == "__main__":
    for n in range(2, 8):
        for _ in range(32):
            ordered(n)
    print("192 forward and reverse comparisons")
    tensor()
