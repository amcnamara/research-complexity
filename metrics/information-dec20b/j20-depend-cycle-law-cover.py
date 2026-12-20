"""Exact binomial shifts, covered signal tests, and a numerical factor replay."""
from itertools import product
from math import comb, prod

import numpy as np


def shifted():
    tests = 0
    for k in range(1, 101):
        for a in range(k+1):
            s = 2*a-k
            for t in (-1, 1):
                b = a+int(t>0)
                assert 2*comb(k, a)*(k+1) == (k+t*s+2)*comb(k+1, b)
                tests += 1
    return tests


def packing():
    trials = comparisons = 0
    for n in range(2, 7):
        signs = list(product((-1, 1), repeat=n))
        for weights in ([3]*n, [1 << i for i in range(n)], list(range(1, n+1))):
            def image(s):
                return sum(x*y for x, y in zip(s, weights))
            radius = min(abs(image(s)) for s in signs)
            good = [s for s in signs if abs(image(s)) <= radius]
            for k in (1, 2):
                for target in signs:
                    seen = {}
                    for tup in product(good, repeat=k):
                        z = tuple(map(sum, zip(*tup)))
                        y = tuple(a+b for a, b in zip(z, target))
                        assert abs(image(y)-image(target)) <= k*radius
                        seen[y] = prod(comb(k+1, (k+1+t)//2) for t in y)
                        comparisons += 1
                    # A crude bound retaining just these shifted realizations.
                    assert sum(seen.values()) >= len(good)**k
                    trials += 1
    return trials, comparisons


def factor():
    rng = np.random.default_rng(230)
    checks = 0
    for n in range(2, 12):
        for m in range(2, 10):
            for rank in (1, 2, 3):
                def covariance(k):
                    a = rng.normal(size=(k, rank))
                    return a@a.T
                P, R = covariance(n), covariance(m)
                B = rng.normal(size=(n, m))
                energy = np.trace(P@B@R@B.T)
                def root(S):
                    vals, V = np.linalg.eigh(S)
                    return (V*np.sqrt(vals+1.e-4))@V.T
                p, r = root(P), root(R)
                u, s, v = np.linalg.svd(p@B@r, full_matrices=False)
                F = np.sqrt(s)[:, None]*np.linalg.solve(p, u).T
                G = np.sqrt(s)[:, None]*np.linalg.solve(r, v.T).T
                assert np.allclose(F.T@G, B, atol=1.e-8)
                assert np.trace(F@P@F.T) <= s.sum()+1.e-8
                assert np.trace(G@R@G.T) <= s.sum()+1.e-8
                assert np.sum(s*s) >= energy-1.e-8
                checks += 1
    return checks


if __name__ == "__main__":
    print("binomial", shifted())
    print("targets and shifts", packing())
    print("regularized cuts", factor())
