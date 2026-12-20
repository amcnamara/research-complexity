"""Finite controls for the feature simplex, price test, and Gaussian cancellation."""
from itertools import product
from functools import reduce
import numpy as np

rng = np.random.default_rng(92142)


def basis(size):
    mat = np.eye(size)
    mat[:, 0] = 1
    Q = np.linalg.qr(mat)[0]*np.sqrt(size)
    Q[:, 0] = 1.
    return Q


def block(sizes):
    q = int(np.prod(sizes))
    words = np.array(list(product(*(range(k) for k in sizes))))
    F = reduce(np.kron, map(basis, sizes))
    assert np.allclose(F.T@F, q*np.eye(q))
    full = (words > 0).all(axis=1)
    W = F[:, (~full) & (words > 0).any(axis=1)]
    Y = F[:, 1:]
    assert np.allclose(Y@Y.T, q*np.eye(q)-1)
    v = (-1.)**words.sum(axis=1) * (words <= 1).all(axis=1)
    assert np.allclose(v@W, 0) and v.sum() == 0
    p = np.exp(rng.uniform(-5, 5, size=q))
    p /= p.sum()
    if v@np.log(p) > 0:
        v *= -1
    assert v@np.log(p) < -1.e-4
    # Face change preserves every proper moment.
    t = p.min()/100
    shifted = p + t*v
    Z = (W.T*v)@W
    assert np.allclose(shifted@W, p@W)
    assert np.allclose((W.T*shifted)@W, (W.T*p)@W + t*Z)
    cov = (Y.T*p)@Y - np.outer(p@Y, p@Y)
    assert np.isclose(cov.trace(), q*(1-p@p))
    # Full-basis cancellation; split at the first site.
    coef = np.log(p)@F/q
    S = []
    for j in np.flatnonzero(full):
        left = int(words[j, 0]*q//sizes[0])
        right = j-left
        assert np.allclose(F[:, j], F[:, left]*F[:, right])
        S.append(np.sqrt(abs(coef[j]))*(F[:, left]+np.sign(coef[j])*F[:, right]))
    clean = np.log(p) - .5*np.sum(np.array(S)**2, axis=0)
    assert np.allclose(clean@F[:, full], 0, atol=1.e-9)
    # Completion in seven blocks, removing a non-coordinate high subspace.
    n = 7
    m = q-1
    laws = rng.dirichlet(.18*np.ones(q), n)
    initial = laws.copy()
    prices = rng.uniform(.2, 1., n)
    modes = rng.normal(size=(2, n*m))
    zeta = .02/q
    u = zeta**2/(n*m)
    for _ in range(12):
        rows = []
        active = []
        for i in range(n):
            a, b = np.argsort(laws[i])[-2:]
            if laws[i, a] < zeta:
                continue
            edge = np.zeros((n, m))
            edge[i] = (Y[a]-Y[b])/np.sqrt(2*q)
            rows.append(edge.ravel())
            active.append(i)
        if not rows:
            break
        E = np.array(rows).T
        H = modes@E
        P0 = E@E.T
        P1 = E@(np.eye(len(rows))-np.linalg.pinv(H)@H)@E.T
        assert np.allclose(P1@P1, P1) and np.allclose(modes@P1, 0)
        loss = np.repeat(prices, m)@(P0-P1).diagonal()
        assert loss <= 2*prices.max() + 1.e-9
        noise = np.sqrt(u)*P1@rng.choice([-1., 1.], n*m)
        laws += noise.reshape(n, m)@Y.T/q
        assert laws.min() >= -1.e-12 and np.allclose(laws.sum(axis=1), 1)
    assert np.allclose(modes@((laws-initial)@Y).ravel(), 0)
    return p.min()


if __name__ == "__main__":
    for alphabet in [(2, 2, 2), (2, 3), (3, 3, 3), (2, 2, 2, 3)]:
        print(alphabet, "16 laws, minimum mass", min(block(alphabet) for _ in range(16)))
