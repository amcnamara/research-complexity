"""Finite controls for the sign-profile hand proof. No optimization oracle."""
from fractions import Fraction as F
from math import acosh, comb, erf, exp, log, pi, sqrt

import numpy as np


def Phi(x):
    return (1 + erf(x / sqrt(2))) / 2


def phi(x):
    return np.exp(-x * x / 2) / sqrt(2 * pi)


def binomial(n):
    # Relative weights avoid converting a large integer directly to a float.
    k = np.arange(n + 1)
    left = np.arange(n // 2, 0, -1, dtype=float)
    assert n % 2 == 0
    ratios = np.cumprod(left / (n + 1 - left))
    w = np.r_[ratios[::-1], 1., ratios]
    w /= w.sum()
    assert abs(w[n // 2] - comb(n, n // 2) / 2**n) < 1e-13
    return (2 * k - n) / sqrt(n), w


def overlap_control():
    # Three modes equally weighted. Fair signs, opposite pairs, equal pairs.
    # At pair endpoints the mode determines variance 2, 0 or 4.
    # Count words in either constrained mode and its own posterior mass.
    for m in (2, 5, 20, 1000):
        r = F(1, 2**m)
        fair_part = (1 - 2*r) / 3 + 2*r*r/(1+r)
        per_special = r/(1+r)
        alpha = fair_part + 2*per_special
        assert alpha == (1-2*r)/3 + 2*r
        # The mean variance alone is exactly fair even before selection.
        assert (fair_part + 2*per_special)/alpha == 1
        assert per_special / alpha <= 3*r
        # Restricting retention to one bad mode consumes m log 2 nats.
        assert per_special <= r
    print("pair modes: 4 exact overlaps, last bad mass below 3 * 2^-1000 per mode")


def thresholds():
    sigma = 0.45
    c = sqrt(2*log(1/sigma)/(sigma**-2-1))
    narrow = 2*(Phi(c/sigma) - Phi(c))
    # Solve 2 cosh(a) - 1/(2 cosh(a)) = exp(5/2).
    y = exp(2.5)
    a = acosh((y + sqrt(y*y+4))/4)

    def event(t):
        return Phi(3-t)-Phi(2-t)+Phi(-2-t)-Phi(-3-t)

    vals = [event(t) for t in np.linspace(-7, 7, 1401)]
    assert max(vals) <= event(a) and event(a) > event(0) + .12

    def pieces(x):
        dist = np.maximum.reduce([np.zeros_like(x), 2-abs(x), abs(x)-3])
        q = .5*(phi(x-a)+phi(x+a))
        u = 3*np.maximum(0, abs(x)-2)*np.maximum(0, 3-abs(x))
        return q, q*np.exp(-dist**2), u

    grid = np.linspace(-12, 12, 240001)
    q, vq, u = pieces(grid)
    gain = 1 - vq.sum()/10000
    p = vq + gain * u
    assert abs(p.sum()/10000 - 1) < 2e-8
    assert abs(abs(p-q).sum()/20000 - gain) < 2e-8
    for w in (0., .2, .4, .6, .8, 1.):
        alt = w*phi(grid-a)+(1-w)*phi(grid+a)
        assert abs(p-alt).sum()/20000 > gain + .001
    print("narrow and two-interval TV, positive shift", narrow, gain, a)
    for n in (128, 2048, 32768):
        z, fair = binomial(n)
        # These are whole-word errors, using symmetry within count fibers.
        tilt = np.exp(-.5*(sigma**-2-1)*z*z)
        dn = .5*abs(fair*(tilt/(fair @ tilt)-1)).sum()
        _, _, u = pieces(z)
        dist = np.maximum.reduce([np.zeros_like(z), 2-abs(z), abs(z)-3])
        two = np.cosh(a*z)*np.exp(-.5*a*a-dist**2)
        central = u > 0
        two[central] += gain*u[central]/phi(z[central])
        two /= fair @ two
        shift = np.cosh(a*z)
        shift /= fair @ shift
        dt = .5*abs(fair*(two-shift)).sum()
        assert abs(dn-narrow) < 2/n and abs(dt-gain) < 60/n
        print("sign count", n, "TV", dn, dt)
    return a


def split_control(a):
    for k in range(1, 9):
        shifts = a*(2*np.arange(k) - k + 1)
        weights = np.arange(1, k+1, dtype=float)
        weights /= weights.sum()
        freq = np.arange(k) * (2*pi*sqrt(2)/(2*a))/k
        matrix = np.exp(1j*np.outer(freq, shifts/sqrt(2)))
        kernel = (matrix * weights) @ matrix.conj().T
        actual = np.exp(-freq**2/2)
        kernel = kernel * np.outer(actual, actual)
        assert np.linalg.matrix_rank(kernel, tol=1e-12) == k
    # Same marginal optimum and wrong contrast shift. Joint TV is larger.
    x = np.linspace(-9, 9, 3601)
    target = phi(x/.45)/.45
    shifted = phi(x-1)
    tv = .5*abs(target-phi(x)).sum()/200
    joint = sum(abs(target[i]*phi(x)-phi(x[i])*shifted).sum()
                for i in range(len(x))) / 80000
    assert joint > tv + .1
    print("8 Fourier ranks, wrong contrast TV", tv, joint)


if __name__ == "__main__":
    overlap_control()
    split_control(thresholds())
