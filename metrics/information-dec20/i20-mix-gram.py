"""Finite counterchecks for the conditional covariance tilt and the K4 stress case."""
import itertools
import numpy as np

rng = np.random.default_rng(13063969)


def tilt(n):
    # Use an explicit rank-two orthogonal deletion.
    d = 2*n
    V, _ = np.linalg.qr(rng.normal(size=(d, 2)))
    B = np.eye(d)-V@V.T
    R = rng.normal(size=(d, d))
    R += R.T
    np.fill_diagonal(R, 0)
    R /= np.linalg.norm(R, 2)
    eps = .025
    # Symmetric finite tilt support. It tests (4) independently of the Gaussian tail.
    field = rng.uniform(-.08, .08, size=d)
    x = np.array(list(itertools.product([-1, 1], repeat=2)))
    p = np.array([.18, .29, .32, .21])
    m = p @ x
    base = (x.T * p) @ x - np.outer(m, m)
    acc = np.zeros((d, d))
    for sign in (-1, 1):
        for i in range(0, d, 2):
            u = sign*field[i:i+2]
            tab = p + (x@u + eps*R[i, i+1]*x.prod(axis=1))/4
            assert tab.min() > 0 and np.allclose(tab@x, m+u)
            cov = (x.T * tab) @ x - np.outer(m+u, m+u)
            acc[i:i+2, i:i+2] += cov/2
    expected = np.kron(np.eye(n), base)
    for i in range(0, d, 2):
        u = field[i:i+2]
        expected[i:i+2, i:i+2] += eps*R[i:i+2, i:i+2] - np.outer(u, u)
    assert np.allclose(expected, acc)
    # Total covariance with conditional fluctuations projected in physical coordinates.
    a, V0 = np.linalg.eigh(acc)
    S = (V0 * np.sqrt(a)) @ V0.T
    T = np.linalg.solve(S, B@acc@B) @ np.linalg.inv(S)
    assert np.allclose(S@T@S, B@acc@B)
    assert np.linalg.eigvalsh(T).min() > -1.e-10


def repair(n):
    # Clique Gram disturbed by a positive rank-one residual of nonvanishing norm.
    v = np.ones(n)
    v[::2] = -1
    H = np.ones((n, n))
    W = (np.outer(v, v)-np.eye(n))/n
    assert np.linalg.eigvalsh(H-W).min() < -.9
    k = int(np.sqrt(n))
    beta = 1/k
    masks = np.arange(n) % k
    G = (H-W)*(masks[:, None] == masks[None, :]) + beta*np.eye(n)
    G /= 1+beta
    assert np.allclose(np.diag(G), 1) and np.linalg.eigvalsh(G).min() > 0
    return np.linalg.slogdet(np.eye(n)+G)[1] / n


def response():
    # Three independent parts of size three, 2^9 signs per transmission mask.
    part = np.arange(9)//3
    K = np.triu(rng.integers(-7, 8, (9, 9))*(part[:, None] != part[None, :]), 1)
    K += K.T
    z = np.array(list(itertools.product([-1, 1], repeat=9)), dtype=np.int64)
    total = 0
    for mask in itertools.product([1, 2], repeat=9):
        target = (part+mask) % 3
        A = K * (part[:, None] == target[None, :])
        f = np.sign(z@A.T)
        assert ((f@K)*f).sum() == 0
        value = (((z+f)@K)*(z+f)).sum()
        assert value == 2*np.abs(z@A.T).sum()
        total += value
    assert total/(8*len(z)**2) >= np.linalg.norm(K, axis=1).sum()/(8*np.sqrt(3))


if __name__ == "__main__":
    for size in [4, 11, 25]:
        for _ in range(16):
            tilt(size)
    rates = [repair(n) for n in (16, 64, 256)]
    assert rates[0] > rates[1] > rates[2]
    print("48 tilt checks and repaired logdet rates", rates)
    response()
    print("512 masks times 512 sign words")
