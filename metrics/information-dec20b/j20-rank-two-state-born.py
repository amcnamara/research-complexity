"""Checks of (2), the affine Fourier step and the ridge expansion. Python + NumPy."""
from fractions import Fraction as Q
from itertools import product
import numpy as np


def affine(p, q):
    a, b = p
    c, d = q
    return a*c, a*d+b


def block(seed, bits=3):
    # Exact small model. Replace 2^(1/(2T*2^bits)) by a rational base.
    base = Q(33, 32)
    rng = np.random.default_rng(seed)
    groups = []
    coeff = []
    left = 1
    for _ in range(3):
        x, c, u, t = map(int, rng.integers(0, 2**bits, 4))
        p = (1, 4)
        for n, scale in [(x, -8), (c, 1), (u, None), (t, 1)]:
            for j in range(bits-1, -2, -1):
                w = 1 if j < 0 else ((n >> j) & 1) * 2**(j+1)
                g = (base**w, 0) if scale is None else (1, Q(w*scale, 2**(bits+1)))
                p = affine(p, g)
        mid = lambda n: Q(2*n+1, 2**(bits+1))
        a = base**(2*u+1)
        assert p == (a, a*mid(t) + mid(c) - 8*mid(x) + 4)
        groups.append(p)
        coeff.append(left*p[1])
        left *= a
    squares = []
    for sig in product((-1, 1), repeat=3):
        # Right multiplication by diag(1,s) multiplies *both* entries of column 2.
        top, bottom = Q(0), Q(1)
        for (a, z), s in reversed(list(zip(groups, sig))):
            top, bottom = a*top + s*z*bottom, s*bottom
        squares.append(top**2)
    assert sum(squares)/8 == sum(x*x for x in coeff)
    return (Q(0), *coeff)


def quaternion(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def exact():
    vals = [block(i) for i in range(80)]
    sq = lambda z: sum(x*x for x in z)
    for p, q in zip(vals, vals[1:]):
        assert sq(quaternion(p, q)) == sq(p)*sq(q)
    return len(vals)


def frequency():
    # Discrete analogue of Cauchy on a dilation/translational grid.
    rng = np.random.default_rng(7293)
    m = 257
    freq = np.arange(m)
    a = np.arange(1, 9)
    v = np.fft.fft(np.exp(1j*rng.normal(size=m)))/m
    for _ in range(5):
        w = np.fft.fft(np.exp(1j*rng.normal(size=(len(a), m))), axis=1)/m
        mass = np.mean(abs(w)**2, axis=0)
        assert abs(mass.sum()-1) < 1e-13
        shifts = v[np.outer(a, freq) % m]
        v = np.mean(w*shifts, axis=0)
        assert np.all(abs(v)**2 <= mass*np.mean(abs(shifts)**2, axis=0)+1e-18)
    return 5*m


def residual():
    rng = np.random.default_rng(2271)
    normal = lambda: rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
    for _ in range(64):
        a, b, p = normal(), normal(), normal()
        A = a@a.conj().T
        B = a@b.conj().T+b@a.conj().T
        C = b@b.conj().T
        ridge = 0.03125
        J = np.linalg.inv(A+ridge*np.eye(4))
        d = p@B@J
        h = 1/128
        lhs = sum(np.linalg.norm((p/h-s*d)@(a+s*h*b))**2/2 for s in [-1, 1])
        rhs = (np.trace(p@(A/h**2+C-B@J@B)@p.conj().T).real
               -ridge*np.linalg.norm(d)**2+h**2*np.linalg.norm(d@b)**2)
        assert abs(lhs-rhs) < 1e-11*lhs
    return 64


if __name__ == "__main__":
    print("blocks, frequency terms, complex regression tests", exact(), frequency(), residual())
