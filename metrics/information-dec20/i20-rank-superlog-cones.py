"""Diagnostics for the S^5 squared-inner-product lift price."""
from fractions import Fraction as F
from math import comb
import numpy as np


def zonal(k, t):
    """Integral for the pole value, using Z with density (3/4)(1-z²)."""
    return sum(comb(k, 2*j) * (-1)**j * t**(k-2*j)*(1-t*t)**j
               * F(3, (2*j+1)*(2*j+3)) for j in range(k//2+1))


def check_poles():
    # Normalized Gegenbauer recurrence in dimension six.
    points = [F(0), F(1, 2), F(1, 4), F(1, 32), F(1, 1024)]
    for t in points:
        a, b = F(1), t
        for k in range(1, 51):
            assert b == zonal(k, t)
            a, b = b, (2*(k+2)*t*b-k*a)/(k+4)
    s = np.array([0., .5, .125, .015625, 2.**-10, 2.**-16])
    a, b = np.ones_like(s), s.copy()
    worst = 0.
    for k in range(1, 20001):
        if k % 2 == 0:
            change = abs(b[1:]-b[0])/s[1:]**2
            worst = max(worst, max(change))
        a, b = b, (2*(k+2)*s*b-k*a)/(k+4)
    assert worst < 2.
    print(f"250 exact pole tests, 20000-degree recurrence max second ratio {worst:.8g}")


def check_slices():
    rng = np.random.default_rng(6)
    worst = 0.
    for k in (2, 5, 21, 100, 221):
        for _ in range(100):
            a, b = rng.random(k), rng.random(k)
            a = np.sqrt(a/sum(a))
            b = np.sqrt(b/sum(b))
            diag = np.convolve(a, b)
            assert max(diag) <= 1.+1.e-14
            cutoff = int(rng.integers(1, 2*k))
            ratio = np.sum(diag[:cutoff]*np.exp2(np.arange(cutoff)-cutoff))
            assert ratio <= 1.+1.e-14
            worst = max(worst, ratio)
    print(f"500 dyadic level controls, max summed ratio {worst:.6g}")


def check_restriction():
    rng = np.random.default_rng(20)
    for _ in range(100):
        x, y = rng.normal(size=(2, 6))
        x /= np.linalg.norm(x)
        y /= np.linalg.norm(y)
        # First output row y, third row spare. Second segment chooses e1.
        spare = np.r_[np.zeros(6), 1.]
        orthogonal = rng.normal(size=6)
        orthogonal -= y*(y @ orthogonal)
        orthogonal /= np.linalg.norm(orthogonal)
        out = np.array([np.r_[y, 0.], np.r_[orthogonal, 0.], spare])
        assert np.linalg.norm(out @ out.T-np.eye(3)) < 1.e-13
        u = out @ np.r_[x, 0.]
        v = np.array([1., 0., 0.])
        choi = np.diag(2*u*u + np.roll(u*u, 1))-np.outer(u, u)
        assert abs(v @ choi @ v - (x @ y)**2) < 1.e-14
    print("100 Choi restrictions passed")


if __name__ == "__main__":
    check_poles()
    check_slices()
    check_restriction()
