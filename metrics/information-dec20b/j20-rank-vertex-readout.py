"""Small controls for mixed classical and qubit sectors. Run with Python and NumPy."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import numpy as np


def monomial(n, t):
    # The scalar deterministic product has phase i/4 of a turn times integer/2.
    powers = [(1+1j), (1-1j), (-1+1j), (-1-1j)]
    x = np.array([[0., 1.], [1., 0.]])
    z = np.diag([1., -1.])
    w = np.ones((1, 1), complex)
    count = 0
    for k in range(n+1):
        for ds in product(powers, repeat=n-k):
            a = w*prod(ds)
            v = np.linalg.eigvalsh((a+a.conj().T)/2)
            if k:
                predicted = (2*t)**k * 2**((n-k)/2)/2
                assert abs(v[-1]-predicted) < 1e-10
                assert abs(v[0]+predicted) < 1e-10
                if k > 1:
                    assert np.max(abs(v[1:-1])) < 1e-10
            assert k == n or np.max(abs(v)) < (2*t)**n/2
            count += 1
        w = np.kron(w, t*(x+1j*z))
    return count


def threshold():
    count = 0
    # Exact squared eigenvalues at rational visibility, all numbers of hybrid sites.
    for e in [Q(71, 100), Q(708, 1000), Q(7072, 10000), Q(3, 4)]:
        ratio = 2*e*e
        assert ratio > 1
        n, power = 1, ratio
        while power <= 4:
            power *= ratio
            n += 1
        assert power > 4 >= power/ratio
        v = Q(1)
        for j in range(1, n):
            v *= ratio
            assert v < power
            count += 1
    return count


def power(a, n):
    v = np.ones((1, 1), complex)
    for _ in range(n):
        v = np.kron(v, a)
    return v


def two_tops():
    # Two genuine quantum coordinates and two independent classical blocks.
    rng = np.random.default_rng(4261)
    for _ in range(8):
        u = rng.normal(size=2)+1j*rng.normal(size=2)
        u /= np.linalg.norm(u)
        v = np.array([-np.conj(u[1]), np.conj(u[0])])
        p = np.r_[u, 0, 0]
        q = np.r_[.6*u+.8*v, 0, 0]
        a = np.outer(p, p.conj())*.8+np.diag([.2, .2, .4, .6])
        b = np.outer(q, q.conj())*.8+np.diag([.2, .2, .6, .4])
        n = 2
        assert 1-(q.conj()@a@q).real**n > .6
        assert 1-(p.conj()@b@p).real**n > .6
        h = power(a, n)-power(b, n)
        vals, vecs = np.linalg.eigh(h)
        assert vals[-1] > .6 and vals[0] < -.6 and abs(vals[1:-1]).max() <= .6+1e-10
        vs = vecs[:, [0, -1]].reshape(4, 4, 2)
        assert np.linalg.norm(vs[:, 2:]) + np.linalg.norm(vs[2:]) < 1e-10
        def cross(s, t):
            x = np.kron([1, s, 0, 0], [1, t, 0, 0])
            return abs(prod(x@vecs[:, [0, -1]]))
        assert max(cross(s, t) for s, t in product(range(3), repeat=2)) > .01


if __name__ == "__main__":
    two_tops()
    print("8 tensor differences, hybrid spectra", sum(monomial(n, .9) for n in range(3, 7)))
    print("exact near-threshold hybrid counts", threshold())
