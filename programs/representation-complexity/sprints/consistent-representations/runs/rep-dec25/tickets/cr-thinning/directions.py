"""Stress the fixed-terminal projection in result.md using symmetric normal quantiles."""
from math import pi, sqrt, exp, log, lgamma
from statistics import NormalDist

import numpy as np


def quantiles(t):
    normal = NormalDist()
    q = 2**t
    def density_at(k):
        if k == 0:
            return 0.
        return normal.pdf(normal.inv_cdf(k/q))
    density = np.array([density_at(k) for k in range(1+q//2)])
    means = -q * np.diff(density)
    return np.r_[means, -means[::-1]]


def level(m):
    # Incomplete gamma recurrence at half the degrees of freedom.
    a = m/2.
    return exp(a*log(a)-a-lgamma(1+a))


def main():
    rng = np.random.default_rng(27619)
    assert abs(level(1) - sqrt(2/(pi*exp(1)))) < 1e-14
    prev = 1.
    for h in (2, 3, 6, 10, 14):
        bins = quantiles(h)
        residual = 1.-np.mean(bins*bins)
        assert 0 < residual < prev
        prev = residual
        if h <= 3:
            words = np.indices((2**h,)*h).reshape(h, -1).T
        else:
            words = rng.integers(0, 2**h, size=(40000, h))
        g = bins[words]
        u = g/np.linalg.norm(g, axis=1)[:, None]
        err = np.linalg.norm(h*(u.T @ u)/len(u)-np.eye(h), ord=2)
        assert err < (1e-12 if h <= 3 else .06)
        row = [h, residual, err]
        for m in (1, 2):
            y = h*np.sum(u[:, :m]**2, axis=1)/m
            tv = np.mean(abs(y-1))/2
            row.append(tv)
            if h == 14:
                assert abs(tv-level(m)) < .06
        print("dimension, quantization, covariance, TV at one and two rows", *row)
    # Concavity under uniformly permuting unequal eigenvalues.
    z = rng.normal(size=(10000, 4))**2
    weights = np.array([.05, 0., .8, .15])
    for total in (.1, 1., 3.):
        corners = [np.minimum(1., total*(z @ np.roll(weights, k))) for k in range(4)]
        center = np.minimum(1., total*z.mean(axis=1))
        assert np.all(center >= np.mean(corners, axis=0)-1e-12)


if __name__ == "__main__":
    main()
