"""Exact paired-cut decision controls and numerical Gram alignment."""
from fractions import Fraction as F
from itertools import product

import numpy as np


def parity(t):
    signs = (-1, 1)
    p = {(x, a): (1+t*x*a)/4 for x, a in product(signs, repeat=2)}
    # First dictionary is constant. Terminal signed direction at cut one
    # is not in its span. The dual functions are (0,a) at one and zero
    # at zero. They meet the exact unpenalized constraints.
    rho = t/2
    lam = rho/10000
    assert sum(a*t*a/2 for a in signs) == t >= rho
    # The second coordinate supplies a probe. Its true conditional Gram
    # can be measured by a single fresh sibling at cut one.
    pair = {(a, b): sum(2*p[x, a]*p[x, b] for x in signs)
            for a, b in product(signs, repeat=2)}
    measured = sum(a*b*z for (a, b), z in pair.items())
    assert measured == t*t
    assert 1-1/(1+measured) >= t*t/2
    # b1(a)=(1,a)/2 in the augmented dictionary, b0(x,a)=p(x,a).
    # Work in orthonormal coordinates 1,x.
    residual = F(0)
    penalty = F(0)
    for a in signs:
        b = F(1, 2), F(a, 2)
        residual += abs(b[0]-F(1, 2))+abs(t*b[1]-a*t/2)
        penalty += sum(map(abs, b))
        for x in signs:
            residual += abs(p[x, a]-(b[0]+x*t*b[1])/2)
            penalty += abs(p[x, a])
    assert residual == 0
    assert residual+lam*penalty/2 < rho


def interval():
    # Scalar-state version of grid (5) and primal support step (6),
    # with a single coefficient at every node. Exact fractions.
    lam = F(1, 4)
    mesh = 32
    grid = [F(i, mesh) for i in range(-mesh, mesh+1)]
    count = 0
    for r, s, t, prev in product((F(0), F(1, 2), F(2), F(-1, 3)), repeat=4):
        prev = abs(prev)/2
        radius = (abs(s)+abs(t))*prev
        # Child image is an interval; the constraint can be tested exactly.
        hull = max(h for h in grid if abs(r*h) <= radius + 3*lam/4)
        for y in (F(-7, 8), F(0), F(1, 3), F(23, 16)):
            # Piecewise-linear objective with breakpoints at 0 and y/r.
            def cost(b):
                return abs(y-r*b)+(lam/2+radius)*abs(b)
            best = min(cost(F(0)), cost(y/r) if r else cost(F(0)))
            assert best <= hull*abs(y)
            count += 1
    return count


def gram():
    rng = np.random.default_rng(143)
    for m in range(2, 18):
        A = rng.normal(size=(3, m))
        B = A+1e-5*rng.normal(size=A.shape)
        G, K = A.T@A, B.T@B

        def root(X):
            e, U = np.linalg.eigh(X)
            return (U*np.sqrt(e.clip(0)))@U.T
        assert np.linalg.norm(root(G)-root(K))**2 <= np.sqrt(m)*np.linalg.norm(G-K)
    return m-1


if __name__ == "__main__":
    for i in range(100):
        parity(F(1, 2**i))
    print("100 parity decisions, scalar grid cases", interval(), "Gram tests", gram())
