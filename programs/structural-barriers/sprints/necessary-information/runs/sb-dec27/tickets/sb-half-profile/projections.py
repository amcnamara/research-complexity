"""Numerical controls for half.md. Use the repository's NumPy environment."""

from collections import defaultdict
from itertools import combinations, permutations, product
from math import log2

import numpy as np

from controls import split

a, k, m = 6, 3, 64
I = np.eye(m)
X = np.arange(m, dtype=np.uint64)
tol = 2e-8
eta = 0.55


def mm(x, y):
    # Use the explicit contraction for these small matrices.
    z = np.einsum("ij,jk->ik", x, y, optimize=False)
    assert np.all(np.isfinite(z))
    return z


def vec(c):
    return ((np.uint64(c) >> X) & 1).astype(float)


def proj(cols):
    # All products including products of previous data columns with digits.
    terms = [np.ones(m), *cols, *(u*v for u, v in combinations(cols, 2))]
    mat = np.stack(terms)
    val, basis = np.linalg.eigh(mm(mat.T, mat))
    U = basis[:, val < 1e-7]
    Q = mm(U, U.T)
    assert np.max(np.abs(mm(mat, Q))) < tol
    return Q


def distance(H, chi, weights, P):
    # The squared-entry Walsh expansion and the sign of the first two moments.
    F = np.sum(mm(chi, H*H)*chi, axis=1)
    z = a-2*weights
    mass = np.sum(np.diag(H)**2)
    assert min(F) >= -tol and max(F) <= m + tol
    assert abs(F.mean()-mass) < tol and np.sum(z*F) > -tol
    assert np.sum(z*z*F)/m + tol >= a*mass
    assert abs(sum(F[weights <= k-2])/m - np.sum(P*H*H)) < tol


def positive(A):
    assert np.max(np.abs(A-A.T)) < tol
    assert np.linalg.eigvalsh(A)[0] >= -tol


def check(order, limited):
    tau = 0.15 if limited else 0.18
    pop = [split(i) for i in product(range(3), repeat=4) if not limited or i[1] < 2]
    digits = [vec(y) for y in pop[0][:a]]
    chi = np.array([[(-1)**((x & u).bit_count()) for x in range(m)] for u in range(m)])
    weights = np.array([j.bit_count() for j in range(m)])
    C = chi[weights <= k-2]
    P = mm(C.T, C) / m
    stages = edges = 0
    maxima = np.zeros(3)
    total = np.zeros(4)

    def visit(cols, members, level, Q, charged):
        nonlocal stages, edges
        if level == len(order):
            assert len(members) == 1
            return
        stages += 1
        groups = defaultdict(list)
        for table in members:
            groups[table[order[level]]].append(table)
        L = np.zeros((m, m))
        mu = np.zeros(m)
        prior = np.zeros_like(L)
        entropy = 0.0
        M = np.diag((Q.diagonal() <= eta).astype(float))
        N = I-M
        for col, child in groups.items():
            edges += 1
            f = vec(col)
            p = len(child)/len(members)
            entropy -= p*log2(p)
            mu += p*f
            prior += p*np.outer(f, f)
            after = proj(cols+[f])
            loss = Q-after
            positive(loss)
            assert np.max(np.abs(mm(loss, loss)-loss)) < tol
            B = mm(Q*f, P)
            assert np.max(np.abs(mm(after*f, P))) < tol
            positive(loss-mm(B, B.T))
            L += p*loss
            updated = charged + M.diagonal()*loss.diagonal()
            assert np.max(updated) <= eta+tol
            visit(cols+[f], child, level+1, after, updated)
        cov = prior-np.outer(mu, mu)
        assert np.max(np.abs(mm(Q, cov) - cov)) < tol
        e, u = np.linalg.eigh(cov)
        sqrt = mm(u*np.sqrt(e.clip(0, 1)), u.T)
        H = mm(sqrt, sqrt)
        positive(cov-H)
        positive(Q-H)
        selected = sqrt[:, H.diagonal() > tau]
        U, s, _ = np.linalg.svd(selected, full_matrices=False)
        U = U[:, s > 1e-7]
        G = mm(mm(sqrt, I-mm(U, U.T)), sqrt)
        positive(H-G)
        assert np.trace(H-G) <= U.shape[1]+tol
        assert max(G.diagonal()) <= tau+tol
        for B in (H, G):
            distance(B, chi, weights, P)
            positive(L-mm(mm(Q, P*B), Q))
            assert np.sum(B*P*B) <= np.trace(L)+tol
        A = P*G
        positive(tau*I-A)
        lhs = np.sum(A*G)
        rhs = 2*np.trace(mm(M,L))+2*tau*np.trace(mm(N,G))
        assert lhs <= rhs+tol
        maxima[0] = max(maxima[0], np.linalg.norm(mm(M,Q)-mm(Q,M)))
        maxima[1] = max(maxima[1], lhs)
        maxima[2] = max(maxima[2], min(np.trace(H-G), np.trace(G)))
        total[:] += len(members)/len(pop)*np.array(
            [entropy, np.trace(H), np.trace(L), np.trace(mm(M,L))])

    visit(digits, pop, 0, proj(digits), np.zeros(m))
    assert abs(total[0]-log2(len(pop))) < tol
    assert total[2] <= m+tol and total[3] <= eta*m+tol
    return stages, edges, maxima, total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    runs = [check(order, limited) for order in permutations((7, 8, 9))
            for limited in (False, True)]
    print("order and family combinations, prefixes, transitions", len(runs),
          sum(r[0] for r in runs), sum(r[1] for r in runs))
    peaks = np.array([r[2] for r in runs]).max(axis=0)
    assert min(peaks) > tol
    print("max mask commutator, trace pair and smaller of removed and kept traces", peaks)
    totals = np.stack([r[3] for r in runs])
    print("entropy, clipped trace, loss, masked loss (min / max)")
    print(totals.min(axis=0), totals.max(axis=0))
