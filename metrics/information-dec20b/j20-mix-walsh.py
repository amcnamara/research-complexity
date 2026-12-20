"""Run python3.13 -B metrics/information-dec20b/j20-mix-walsh.py."""
from itertools import combinations, product
from math import prod, sqrt

import numpy as np


def subsets(d):
    return [p for k in range(1, d+1) for p in combinations(range(d), k)]


def all_signs(m):
    return 2*((np.arange(1 << m)[:, None] >> np.arange(m)) & 1)-1


def groups():
    # Three rotations of the same group set and one different set.
    # A fifth block with repeated indices would be exposed before coupling.
    raw = [(0, 1, 2, 3), (1, 2, 3, 0), (2, 3, 0, 1), (0, 1, 2, 4), (0, 0, 1, 2)]
    g = np.array([s for s in raw if len(set(s)) == 4])
    assert g.shape == (4, 4)
    u = all_signs(g.size).astype(float)
    x = u.copy()
    for j in range(5):
        ids = np.flatnonzero(g.ravel() == j)
        a = u[:, ids]
        # Dependence and nonzero means inside each group.
        x[:, ids] = 2*((a + np.roll(a, 1, axis=1)) >= 0)-1
    m = x.mean(axis=0)
    v = x-m
    e = v-u
    checks = same_nonzero = 0
    for support in subsets(4):
        if len(support) == 1:
            continue
        def value(arr, col):
            return arr[:, 4*np.arange(4)+col]
        actual = prod(value(x, j) for j in support)
        acc = np.zeros_like(actual)
        for t in [()] + [a for a in subsets(4) if set(a).issubset(support)]:
            bias = prod(m[4*np.arange(4)+j] for j in support if j not in t)
            acc += bias*prod(value(u, j) for j in t)
            for i in t:
                term = bias*prod(value(v if j < i else (e if i == j else u), j) for j in t)
                acc += term
                assert np.all(term.sum(axis=0) == 0)
                cov = term.T @ term / len(term)
                for a, b in combinations(range(4), 2):
                    if set(g[a, t]) != set(g[b, t]):
                        assert cov[a, b] == 0
                        checks += 1
                    elif cov[a, b] != 0:
                        same_nonzero += 1
        assert np.array_equal(acc, actual)
    assert same_nonzero
    print('coupled rows, different-set zeros, same-set nonzeros', len(u), checks, same_nonzero)


def mixtures(d, n):
    x = all_signs(d)
    size = len(x)
    w = np.array([x[:, s].prod(axis=1) for s in subsets(d)])
    assert np.array_equal(w @ w.T, size*np.eye(size-1))
    # Every nonsingleton gets a distinct nonzero shift, including all odd orders.
    c = np.arange(1, len(w)-d+1)/40
    tilt = np.exp(c @ w[d:]/sqrt(n))
    p = tilt/tilt.sum()
    free = size*p.min()
    weights = np.r_[free, p-free/size]
    assert weights.min() >= -1e-13
    table = np.vstack((np.ones(size)/size, np.eye(size)))
    law = np.ones((1, 1))
    prior = np.ones(1)
    for _ in range(n):
        law = np.kron(law, table)
        prior = np.kron(prior, weights)
    output = prior @ law
    samples = np.array(list(product(range(size), repeat=n)))
    assert np.allclose(output, np.prod(p[samples], axis=1), atol=1e-14, rtol=0)
    moment = size**n * (prior @ np.sum(law**2, axis=1))
    assert np.isclose(moment, (1+(1-free)*(size-1))**n)
    a = x[samples].sum(axis=1)/sqrt(n)
    penalty = np.exp(-np.sum((a-.25)**2, axis=1))
    terms = law*penalty
    masses = terms.sum(axis=1)
    actual = (prior*masses) @ (terms/masses[:, None])
    desired = output*penalty
    assert np.allclose(actual/actual.sum(), desired/desired.sum(), atol=1e-14, rtol=0)
    print('block size, length, components, atoms, moment', d, n, len(prior), len(output), moment)


if __name__ == '__main__':
    groups()
    mixtures(3, 3)
    mixtures(4, 2)
    mixtures(5, 2)
