"""Finite checks for i20-mix-strength. Requires NumPy, no RNG."""
from functools import lru_cache
from itertools import product
import numpy as np


def entropy(x):
    return -x @ np.log(x)


def divergence(x, y):
    return x @ (np.log(x) - np.log(y))


def normalized(logx):
    x = np.exp(logx - logx.max())
    return x / x.sum()


def near(x, y):
    assert abs(x - y) < 1e-9, (x, y)


def profile(p, n, matrix, field):
    values = np.array(list(product([-1, 1], repeat=2)), dtype=float)
    words = np.array(list(product(range(4), repeat=n)))
    signs = values[words].reshape(len(words), -1)
    P = np.prod(p[words], axis=1)
    Q = normalized(signs @ field + ((signs @ matrix) * signs).sum(axis=1)/2)
    nu = np.sqrt(P * Q)
    affinity = nu.sum()
    nu /= affinity
    dp, dq = divergence(nu, P), divergence(nu, Q)
    near(dp+dq, -2*np.log(affinity))
    cap = np.max(abs(matrix))
    counts = [0, 0, 0]

    @lru_cache(None)
    def visit(history):
        active = np.flatnonzero(np.array(history) == -1)
        m = len(active)
        if m == 0:
            return np.zeros(4)
        mask = np.all((words == history) | (np.array(history) == -1), axis=1)
        u = nu[mask] / nu[mask].sum()
        q = Q[mask] / Q[mask].sum()
        ids = (2*active[:, None]+np.arange(2)).flatten()
        w = words[mask][:, active]
        x = signs[mask][:, ids]
        mu = u @ x
        A = matrix[np.ix_(ids, ids)]
        s = np.linalg.norm(A) / np.sqrt(2)
        assert s <= 2*m*cap + 1e-10
        marg = np.array([np.bincount(w[:, i], weights=u, minlength=4)
                         for i in range(m)])
        d = np.array([divergence(v, p) for v in marg])
        information = np.zeros((m, m))
        for i, j in product(range(m), repeat=2):
            if i >= j:
                continue
            pair = np.bincount(4*w[:, i]+w[:, j], weights=u, minlength=16)
            information[i, j] = information[j, i] = divergence(
                pair, np.outer(marg[i], marg[j]).flatten())
        h = divergence(u, q)
        bad = np.flatnonzero(d > 0.025)
        cov = (x.T * u) @ x - np.outer(mu, mu)
        loss = (A*cov).sum()/2
        z = np.sqrt(max(0, information.sum()/2))
        assert abs(loss) <= 4*s*z + 1e-7
        if len(bad):
            counts[0] += 1
            choose = [bad[0]]
        else:
            counts[1] += 1
            choose = range(m)
            # Entropy by concavity conditional on Gaussian signs.
            eps = 0.025
            t = (1 + mu[:, None] + eps*np.array([-1, 1]))/2
            assert t.min() > 0 and t.max() < 1
            trial_h = -(t*np.log(t)+(1-t)*np.log1p(-t)).sum()/2
            gain = 0
            if s > 0:
                R = np.eye(2*m) + A/(np.sqrt(2)*s)
                assert np.linalg.eigvalsh(R).min() > -1e-12
                gain = eps**2 * (A*np.arcsin(R)).sum()/np.pi
                assert gain + 1e-12 >= eps**2*np.sqrt(2)*s/np.pi
            assert h+loss+1e-10 >= trial_h-entropy(u)+gain
            if h < 0.04*m:
                counts[2] += 1
                assert trial_h-entropy(u) > 0.061*m
                assert information.sum()/m + 1e-12 >= (
                    0.0002**2 / (32*(1+m*min(1, cap)**2)))
        accum = np.zeros(4)
        for i in choose:
            branch = np.zeros(4)
            for v in range(4):
                nxt = list(history)
                nxt[active[i]] = v
                branch += marg[i, v] * visit(tuple(nxt))
            near(branch[0], d.sum()-d[i]+information[i].sum())
            branch[1] += d[i]
            branch[2] += information[i].sum()
            branch[3] += divergence(marg[i], np.bincount(w[:, i], weights=q,
                                                         minlength=4))
            accum += branch / len(choose)
        accum[0] = d.sum()
        return accum

    initial, dsum, isum, qsum = visit((-1,)*n)
    near(dsum, dp)
    near(qsum, dq)
    near(isum + initial, dp)
    return counts


def check_profiles():
    p = normalized(np.array([0.91, -0.79, -0.97, 0.85]))
    n = 4
    i, j = np.indices((2*n, 2*n))
    counts = []
    for pattern in [np.ones_like(i), (-1)**(i+j), 1-2*((i+j+i*j)%3 == 0)]:
        for a in [0, 0.15, 0.30, 0.4, 0.5, 0.85, 2.75]:
            A = -a*pattern*(i//2 != j//2)
            for field in [np.zeros(2*n), np.linspace(-1.1, 1.3, 2*n)]:
                counts.append(profile(p, n, A, field))
    print(len(counts), "profiles, bad / good / low KL good histories",
          np.sum(counts, axis=0))


def frame():
    # Pair overlaps reduce by translation to differences from the zero polynomial.
    q = 7
    freq = [0]*4
    for a, b, c, d in product(range(q), repeat=4):
        if not (a or b or c or d):
            continue
        roots = sum((a+x*(b+x*(c+x*d))) % q == 0 for x in range(q))
        assert roots <= 3
        freq[roots] += 1
    assert sum(freq) == q**4-1 and freq[3]
    print("F7 cubic differences by number of roots", freq)


if __name__ == "__main__":
    check_profiles()
    frame()
