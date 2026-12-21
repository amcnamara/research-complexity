"""Numerical DFT checks with exact rational oracle inputs."""
from fractions import Fraction as F
from math import comb
import numpy as np


def oracle(n, w, sums):
    # No row access. Convert powers exactly before numerical evaluation.
    flip = max(w) > 1-min(w)
    if flip:
        w = tuple(1-x for x in w)
        sums = [sum((-1)**j*comb(i, j)*sums[j] for j in range(i+1))
                for i in range(len(sums))]
    z = np.exp(2j*np.pi*np.arange(n+1)/(n+1))
    t = float(max(w))*np.abs(z-1)
    keep = t <= n**(-0.25)
    coeff = np.zeros_like(z)
    coeff[keep] = np.exp(sum(((-1)**(j-1)*float(sums[j])/j)*(z[keep]-1)**j
                             for j in range(1, len(sums))))
    raw = np.fft.fft(coeff).real/(n+1)
    assert abs(raw.sum()-1) < 1e-10
    positive = np.maximum(raw, 0)
    return (positive/positive.sum())[::(-1 if flip else 1)], t, keep, coeff


def verify(n, w, d):
    # Four equally frequent rows, with one heavy coordinate in each.
    u = [(sum(w)+4*x)/8 for x in w]
    sums = [(n//4)*sum(x**j for x in u) for j in range(d+1)]
    p, t, keep, coeff = oracle(n, w, sums)
    direct = np.ones(1)
    for x in u:
        for _ in range(n//4):
            direct = np.convolve(direct, [float(1-x), float(x)])
    target = direct[::-1] if max(w) > 1-min(w) else direct
    error = np.abs(coeff - (n+1)*np.fft.ifft(target))
    bound = np.exp(-n*t**2/128)*np.where(keep, 4*n*t**(d+1), 1)
    assert np.all(error <= bound+1e-10)
    tv = np.abs(p-direct).sum()/2
    assert tv <= np.sqrt(n+1)*max(error)+1e-10
    return tv


if __name__ == '__main__':
    tests = 0
    for n in (16, 64, 256, 1024):
        a = F(1, n*n)
        for d in (4, 7):
            controls = [(0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 0, 0),
                        (F(1, 2),)*4, (0, a, 2*a, a), (1, 1-a, 1-a, 1-2*a),
                        (F(1, 2)+a, F(1, 2), F(1, 2)-a, F(1, 2)),
                        (F(1, 8), F(1, 4), F(1, 2), F(1, 3))]
            errors = [verify(n, tuple(map(F, w)), d) for w in controls]
            tests += len(errors)
            print(n, d, "largest TV", max(errors))
    print("DFT controls", tests)
