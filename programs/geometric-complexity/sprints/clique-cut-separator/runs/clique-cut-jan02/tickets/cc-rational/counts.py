"""Pair-preserving sparsification, count components and a broken symmetry test."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb
from checks import moments


def signature(a, n):
    return (1, *(int(i in a) for i in range(n)),
            *(int(i in a and j in a) for i, j in combinations(range(n), 2)))


def dependence(cols):
    """A relation on the given columns, or None. Exact small check only."""
    pivots = {}
    for i, col in enumerate(cols):
        x = list(map(Q, col)) + [Q(j == i) for j in range(len(cols))]
        for j in range(len(col)):
            if not x[j]:
                continue
            if j not in pivots:
                pivots[j] = [a/x[j] for a in x]
                break
            x = [a-x[j]*b for a, b in zip(x, pivots[j])]
        else:
            return x[len(col):]
    return None


def compress(mu, n):
    cols = {a: signature(a, n) for a in mu}
    mu = dict(mu)
    while True:
        rel = dependence([cols[a] for a in mu])
        if rel is None:
            return mu
        terms = list(zip(mu, rel))
        step = min(mu[a]/c for a, c in terms if c > 0)
        mu = {a: mu[a]-step*c for a, c in terms if mu[a] != step*c}
        assert all(x > 0 for x in mu.values())


def layer(n, s):
    mu = {frozenset(): Q(1)}
    for j in range(s):
        nxt = {}
        for a, p in mu.items():
            for i in range(n):
                if i not in a:
                    b = a | {i}
                    nxt[b] = nxt.get(b, Q())+p/(n-j)
        mu = compress(nxt, n)
        h, z = moments(mu, n)
        assert set(h) == {Q(j+1, n)}
        assert set(z.values()) == {Q(j*(j+1), n*(n-1))}
    return len(mu)


def count_components(h, z):
    k = len(h)
    def pair(i, j):
        return h[i] if i == j else z[min(i, j), max(i, j)]
    groups = []
    for i in range(k):
        for g in groups:
            j = g[0]
            if h[i] == h[j] and all(pair(i, l) == pair(j, l)
                                    for l in range(k) if l not in (i, j)):
                g.append(i)
                break
        else:
            groups.append([i])
    covariance = [[sum(pair(i, j)-h[i]*h[j] for i in a for j in b)
                   for b in groups] for a in groups]
    unseen = set(range(len(groups)))
    ranks = []
    while unseen:
        comp = {unseen.pop()}
        while True:
            add = {j for j in unseen if any(covariance[i][j] for i in comp)}
            if not add:
                break
            comp.update(add)
            unseen.difference_update(add)
        basis = []
        for i in comp:
            if dependence(basis + [covariance[i]]) is None:
                basis.append(covariance[i])
        ranks.append(len(basis))
    return sorted(ranks)


def covariance_examples():
    # Independent, nonuniform binary choices have two singleton
    # classes and rank one within each connected component.
    h = [Q(1, 3), Q(2, 3)]*6
    z = {(i, j): Q(0) if i//2 == j//2 else h[i]*h[j]
         for i, j in combinations(range(len(h)), 2)}
    assert count_components(h, z) == [1]*6
    for n, s in ((9, 3), (12, 4)):
        mu = {frozenset(a): Q(1, comb(n, s)) for a in combinations(range(n), s)}
        assert count_components(*moments(mu, n)) == [0]
        for a in mu:
            edges = sum((i+1) % n in a for i in a)
            mu[a] = mu[a]/2 + Q(edges, 2*n*comb(n-2, s-2))
        h, z = moments(mu, n)
        assert set(h) == {Q(s, n)} and len(set(z.values())) == 2
        assert z[0, 1]-z[0, 2] == Q(comb(n-4, s-2), 2*n*comb(n-2, s-2))
        assert count_components(h, z) == [n-1]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for n, s in ((5, 2), (6, 3), (7, 3)):
        print("Uniform choices and retained masks", comb(n, s), layer(n, s))
    covariance_examples()
    print("Count components and cycle perturbation passed")
