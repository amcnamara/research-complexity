"""Numerical checks for dyadic scales and exact integer conditional path controls."""
from itertools import combinations, product
import numpy as np

rng = np.random.default_rng(31072)


def part(D, threshold):
    if D.size == 0:
        return D.copy(), 0
    a, U = np.linalg.eigh(-D)
    H = (U*np.maximum(0, a-threshold))@U.T
    return H, np.count_nonzero(a > threshold + 1.e-10)


def price(D, M, K):
    H, r = part(D, K)
    X = part(D, 2**M*K)[0]
    for j in reversed(range(M)):
        X = .5*(X + part(D, 2**j*K)[0])
    return H, r, X


def keep(D):
    # D already has the diagonal price and slack subtracted.
    n = D.shape[0]//2
    for size in range(n, 0, -1):
        for blocks in combinations(range(n), size):
            rows = (2*np.array(blocks)[:, None] + [0, 1]).ravel()
            if np.linalg.eigvalsh(D[np.ix_(rows, rows)])[-1] < 1.e-10:
                return rows
    return np.array([], dtype=int)


def levels(J, stages, K=1.5, M=4, delta=.23):
    mass = drop = gain = rank = 0.
    n = J.shape[0]//2
    collected = 0
    for step in range(stages):
        if not J.size:
            break
        # Units at the current threshold.
        eig = np.linalg.eigvalsh(J)
        assert eig[-1] <= 1+1.e-10
        F = np.maximum(eig, 0).sum()
        H, r, X = price(J, M, K)
        rank += r
        mass += F
        gain += H.trace()*(1 if not step else .5)
        X2 = price(J, M, 2*K)[2]
        diff = part(J, 2**M*K)[0] - part(J, 2**(M+1)*K)[0]
        assert np.allclose(X-X2/2, H/2 + diff/2**(M+1))
        h = H.diagonal()
        chosen = keep(J-np.diag(h+delta))
        block = chosen.reshape(-1, 2)
        large = (h[block] >= .25).any(axis=1)
        if large.any():
            sub = block[large]
            select = sub[np.arange(len(sub)), h[sub].argmax(axis=1)]
            G = np.diag(h[select]+delta)-J[np.ix_(select, select)]
            G /= np.sqrt(np.outer(G.diagonal(), G.diagonal()))
            a = np.linalg.eigvalsh(G)
            assert a[0] > -1.e-9
            assert (a/(1+a)).sum() <= 5*r + 4*delta*len(sub) + 1.e-9
            collected += len(sub)
        nxt = block[~large].ravel()
        removed = np.setdiff1d(np.arange(len(J)), nxt)
        J = J[np.ix_(nxt, nxt)]
        change = X.trace()-price(J, M, K)[2].trace()
        assert change >= X.diagonal()[removed].sum()-1.e-9
        drop += change
        J *= 2.
    assert mass <= 4*n+1.e-8 and K*rank <= mass+1.e-8
    assert drop <= gain + 4*n/2**M + 1.e-8
    return collected, rank


def adaptive():
    # Exactly sum the weighted quadratic jump and conditional covariance
    # sides of (6) over the full sign cube with nonuniform integer weights.
    from fractions import Fraction
    X = np.array(list(product((-1, 1), repeat=8)), dtype=int)
    weights = rng.integers(1, 42, size=len(X))
    A = rng.integers(-4, 5, size=(8, 8))
    J = A+A.T
    J[np.arange(8)[:, None]//2 == np.arange(8)//2] = 0

    def q(v):
        return int(v @ J @ v)

    def recurse(idx, rest, depth):
        if not rest:
            return 0, 0
        s = weights[idx] @ X[idx]
        w = int(weights[idx].sum())
        # The next block depends on the conditional law at this node.
        k = max(rest, key=lambda i: abs(s[2*i])+abs(s[2*i+1]))
        label = X[idx, 2*k]*2 + X[idx, 2*k+1]
        cov = sum(int(weights[i])*q(X[i]) for i in idx)-Fraction(q(s), w)
        left, right = (1 if depth == 0 else 2**(depth-1))*cov, -Fraction(q(s), w)
        child = 0
        for a in np.unique(label):
            piece = idx[label == a]
            t = weights[piece] @ X[piece]
            right += Fraction(q(t), int(weights[piece].sum()))
            l, r = recurse(piece, rest-{k}, depth+1)
            left += l
            child += r
        return left, (2**depth)*right + child
    l, r = recurse(np.arange(len(X)), set(range(4)), 0)
    assert l == r and l != 0


def run():
    for _ in range(24):
        adaptive()
    for _ in range(48):
        D = rng.normal(size=(14, 14))
        D += D.T
        D[np.arange(14)[:, None]//2 == np.arange(14)//2] = 0.
        levels(D/np.linalg.eigvalsh(D)[-1], 16)
    # Two separated negative cliques, one sign per pair.
    J = np.zeros((48, 48))
    for i, a in [(0, 1.), (24, 2.**-120)]:
        J[i:i+24:2, i:i+24:2] = a*(np.eye(12)-1)
    got = levels(J, 121)
    assert got[0] == 24 and got[1] >= 2
    print("24 exact adaptive identities, 48 signed cases, 121 levels", got)


if __name__ == "__main__":
    run()
