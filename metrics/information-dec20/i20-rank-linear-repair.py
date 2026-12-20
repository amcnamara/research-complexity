"""Check two-cut signed interpolation, budget separation and clock coefficients."""
from fractions import Fraction as F
from math import comb
import numpy as np


def interpolation():
    # A normalized rank-one column space, and signed extension of its dual.
    rng = np.random.default_rng(2026)
    x = np.array([.2, .3, .5, 0.])
    h = np.array([1, 1, 1, -1])
    a = rng.random((5, 8))
    A = np.einsum('x,yz->xyz', x, a/a.sum())
    B = rng.random((4, 5, 2)) @ rng.random((2, 8))
    B[-1] *= 10
    B /= B.sum()
    C = np.einsum('x,iyz,i->xyz', x, B, h)
    assert C.min() < 0
    assert np.linalg.matrix_rank(C.reshape(4, -1)) == 1
    assert np.linalg.matrix_rank(C.reshape(-1, 8)) == 2
    assert np.sum(abs(C-A)) <= np.sum(abs(B-A)) + 1e-12


def obstruction():
    eta = F(1, 127)
    for m in range(1, 26):
        M = 2**m
        gap = eta*(M-1)/(2*M*M)
        for j in range(m+1):
            # Group the M columns into s equal blocks. Use constant
            # majorants on each full block. This saturates the diagonal
            # lower bound, without imposing the off-diagonal constraints.
            s = 2**j
            mass = s * (M//s)**2 * gap
            assert s * mass == eta*(M-1)/2


def clocks():
    # Expand the binomial truncation in k-draw hit counts two ways.
    for k in range(1, 17):
        c = [F(1)]
        for j in range(1, k+1):
            c.append(c[-1]*F(2*j-3, 2*j))
        values = [sum(c[j]*2**j*F(comb(l, j), comb(k, j))
                      for j in range(l+1)) for l in range(k+1)]
        assert max(map(abs, values)) <= 2**k
        for p in [F(0), F(1, 4), F(1, 3)]:
            a = sum(c[j]*(2*p)**j for j in range(k+1))
            b = sum(comb(k,l)*p**l*(1-p)**(k-l)*values[l] for l in range(k+1))
            assert a == b
            assert abs(float(a)-(1-2*float(p))**.5) <= (2/3)**(k+1)


if __name__ == "__main__":
    interpolation()
    obstruction()
    clocks()
    print("signed interpolation, 350 diagonal bounds and 48 rational count checks passed")
