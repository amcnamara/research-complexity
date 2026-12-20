"""Check small binary support cases, paired refresh and grouping. Requires NumPy."""
from itertools import product

import numpy as np


def entropy(x):
    p = x[x > 0]
    return -p @ np.log(p)


def covariance(p, w):
    z = w - p @ w
    return z.T @ (p[:, None]*z)


def check(d):
    signs = np.array(list(product([-1, 1], repeat=d)))
    parity = signs.prod(axis=1)
    k = len(parity)
    w = np.column_stack([signs[:, cols].prod(axis=1)
                         for cols in product([False, True], repeat=d)
                         if any(cols) and not all(cols)])
    A = np.column_stack([np.ones(k), w])
    assert np.all(parity @ A == 0)
    rank = np.linalg.matrix_rank
    assert rank(A) == k-1
    count = flat = 0
    for mask in range(1, 2**k-1):
        seen = np.array([bool(mask & (1 << i)) for i in range(k)])
        missing = parity[~seen]
        if not np.all(missing == missing[0]):
            continue
        v = missing[0]*parity
        assert min(v[~seen]) > 0
        p = seen / seen.sum()
        q = p + v/(2*k)
        assert min(q) > 0
        old = covariance(p, w)
        new = covariance(q, w)
        fits = rank(old) == rank(new)
        assert fits == (len(missing) == 1)
        flat += int(fits)
        # A nonproduct law with equal marginal p at both sites.
        nu = (np.diag(p) + np.outer(p, p))/2
        t = .01
        R = (1-t)*np.eye(k) + t*q[None, :]
        M = R.T @ nu @ R
        r = (1-t)*p + t*q
        assert np.max(abs(M.sum(axis=0)-r)) < 1e-13
        z = w - p @ w
        assert np.max(abs(r @ z)) < 1e-13
        assert np.max(abs(z.T @ M @ z - (1-t)**2*z.T @ nu @ z)) < 1e-13
        assert entropy(M)-entropy(nu) >= 2*(entropy(r)-entropy(p))-1e-13 > 0
        count += 1
    even = parity == 1
    # Two copies, every product of one proper feature in each.
    G = np.kron(A, A)
    rows = np.kron(even, even)
    base = G[rows]
    assert rank(base) == rows.sum()
    for r in G[~rows]:
        assert rank(np.vstack([base, r])) == rows.sum()+1
    print(f"d={d}: {count} violating supports, {flat} allow local insertion in span, "
          f"{len(rows)-rows.sum()} excluded paired rows tested")


if __name__ == "__main__":
    for d in range(2, 5):
        check(d)
