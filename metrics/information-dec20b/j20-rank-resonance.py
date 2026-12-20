"""Small exact residue bridges and numeric tests of asymptotic formulas."""
from fractions import Fraction as F
from itertools import product
from math import cos, exp, pi, sqrt

import numpy as np


def bridges():
    cells = 0
    for n in range(1, 8):
        for h in range(1, n+1):
            for target in range(h):
                for p in (F(1, 2), F(2, 5)):
                    prob = (1-p, p)
                    back = [[F(j == target) for j in range(h)]]
                    for _ in range(n):
                        v = back[-1]
                        back.append([sum(prob[x]*v[(j+x) % h] for x in (0, 1))
                                     for j in range(h)])
                    assert back[n][0] > 0
                    total = F(0)
                    for path in product((0, 1), repeat=n):
                        mass, j = F(1), 0
                        for i, x in enumerate(path):
                            nxt = (j+x) % h
                            if mass:
                                mass *= prob[x]*back[n-1-i][nxt]/back[n-i][j]
                            j = nxt
                        k = sum(path)
                        assert mass == (p**k*(1-p)**(n-k)/back[n][0] if j == target else 0)
                        total += mass
                        cells += 1
                    assert total == 1
    print("exact conditioned words", cells)


def quarter_turn(n, c):
    # Quarter turn per sign. The sign sum always has odd parity.
    assert n % 4 == 1
    b = n // 2
    k = np.arange(n+1)
    left = np.arange(b, 0, -1, dtype=float)
    tail = np.cumprod(left/(n+1-left))
    w = np.r_[tail[::-1], 1., 1., tail]
    w /= w.sum()
    x = (2*k-n)/sqrt(n)
    assert abs(w @ x**2 - 1) < 2e-12
    fair = (w @ abs(np.sin(c*x))) / 4
    altered = 0
    for r in (0, 1):
        z = x[k % 2 == r]
        weights = w[k % 2 == r]
        for y in (-1, 1):
            j = y*(-1)**r
            target = weights*(1 + j*np.sin(c*z)/2)/2
            model = weights*np.exp(j*c*z/2)
            model /= 4*model.sum()
            altered += abs(target-model).sum()/2
    return fair, altered


def harmonic():
    count = 0
    for b in (2, 5, 13, 21):
        v = np.arange(-b, b+1, 2)
        for h in (1, 2, 5):
            for r in range(h):
                raw = np.arange(1, b+2, dtype=float)**2
                raw[np.arange(b+1) % h != r] = 0
                if not raw.any():
                    continue
                w = raw/raw.sum()
                var = w @ v**2 - (w @ v)**2
                for u in (.01/b, .2/b, .5/b):
                    phase = np.exp(1j * (pi/h + u) * v)
                    assert abs(w @ phase)**2 <= 1-u*u*var/2 + 1e-13
                    count += 1
    print("Fourier checks inside residues", count)
    # A nonzero rational perturbation can restore a lattice at each n.
    # n = m^4, base angle pi/7, perturbation pi/m.
    for m in (16, 64, 256):
        n = m**4
        bound = max(abs(cos(j*(pi/7+pi/m)))**n for j in range(1, 9))
        assert bound < 1e-8
    print("3 divergent rational schedules")


if __name__ == "__main__":
    bridges()
    harmonic()
    for n in (65, 1025, 16385):
        for c in (.2, .1, .05, .025):
            first, second = quarter_turn(n, c)
            print(n, c, "fair/c", first/c, "altered/c^2", second/c**2)
            assert .18 < first/c < .21 and .05 < second/c**2 < .08
