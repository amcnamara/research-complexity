"""One exact policy witness at u=80 plus asymptotic parameter spot checks.

The finite example uses two coordinate directions, without the asymptotic
block partition. The physical matrices have 6400 entries. Operations on
their signal and mask coordinates below are exact by the skew minor.
"""
from itertools import combinations
from math import comb, prod

from checks import basis, unit


def witness():
    u, k, q = 80, 10, 2
    p, h = k*u//8, u//3
    n = u - q
    m = (3*n+3)//4
    r = n-m-1
    assert p + q*u == k*h == 260
    assert k <= u//8 and r == 18
    # Signal tables for e_0 and e_1, all first, then p cleanup labels in use.
    # Include all u coordinate tables in storage, pad to u^3 with zero signals.
    # Use nodes t=1,...,p on cleanup and t>p on every signal or unused label.
    # M_j = (u+2) I + ones + E_ab. Pick different a<b in [q,q+m).
    # The diagonal dominates even after adding a coordinate signal.
    coords = list(combinations(range(q, q+m), 2))[:p]
    assert len(coords) == p and len(set(coords)) == p
    assert (u+3) > (u-1) + 1 + 1 and u*u + p <= u**3

    def mask_cell(j, a, b):
        return (u+2)*int(a == b) + 1 + int(coords[j] == (a, b))

    # Projection kills the first q rows. Measured on the p designated
    # skew entries, the compressed mask map is exactly the identity.
    for j in range(p):
        assert tuple(mask_cell(j, a, b) - mask_cell(j, b, a)
                     for a, b in coords) == unit(p, j)

    # Vandermonde cleanup basis. Lagrange evaluation at each later signal
    # node gives all nonzero cleanup coefficients. To check the whole
    # expansion, use the common denominator formula for integer nodes.
    def weights(t):
        assert t > p
        return tuple((-1)**(p-j) * comb(t-1, j-1) * comb(t-j-1, p-j)
                     for j in range(1, p+1))

    cleanup = [weights(p+i+1) for i in range(q*u)]
    vandermonde = [tuple(j**power for j in range(1, p+1)) for power in range(p)]
    for i, row in enumerate(cleanup):
        for power, values in enumerate(vandermonde):
            assert sum(c*x for c, x in zip(row, values)) == (p+i+1)**power
    assert prod(j-i for i, j in combinations(range(1, p+1), 2)) != 0
    for c in range(u):
        # Query 2 e_0 + 3 e_1. Every label is necessary in the unique
        # solution since the signal coordinates are independent, the
        # cleanup matrix is invertible and all these weights are nonzero.
        assert all(2*x + 3*y != 0 for x, y in zip(cleanup[c], cleanup[u+c]))

    # Correction restores the signal plus two features of each last column
    # in separate mask coordinates. Their determinant on e_0,e_1 is one.
    def error(i, c):
        return tuple((int(j == 2*c) + (i+1)*int(j == 2*c+1))
                     for j in range(p))

    surviving = [error(i, c) for c in range(r) for i in range(q)]
    assert basis(surviving)[0] == q*r
    residuals = [tuple(2*x + 3*y for x, y in zip(error(0, c), error(1, c)))
                 for c in range(r)]
    assert basis(residuals)[0] == r

    # Compute actual intersection with E_a in independent signal+mask
    # coordinates. This permits completely new coefficients.
    graph = [unit(q*u, i*u+c) + (error(i, c-u+r) if c >= u-r else (0,)*p)
             for i in range(q) for c in range(u)]
    rank, reduce_row = basis(graph)
    assert rank == q*u
    outputs = [tuple(2*int(j == c) + 3*int(j == u+c) for j in range(q*u+p))
               for c in range(u)]
    assert basis(graph + outputs)[0] - rank == r
    assert sum(not reduce_row(x)[0] for x in outputs) == u-r

    # Nonzero signal groups of unchanged outputs contribute u-r-k apiece.
    # Every changed label would force the whole input space.
    assert u-r-k > 0 and k*h-k*u < 0
    assert q*r - basis(surviving)[0] + r < n-m
    print("u=80, k=10, list=260, bank=100, retained labels=36,"
          " compressed nullity=0, decoded rank=actual loss=18 < 19")


def scales():
    for exponent in (24, 40, 64, 128):
        u = 3 * 2**exponent
        for k in (2**(exponent//2+1), u//u.bit_length()):
            h, g, p = u//3, k//32, k*u//8
            b = (u+g-1)//g
            # A finite spot check, not the proof for arbitrary constants.
            w = 2 if k*k <= 4*u else max(1, u.bit_length()//16)
            r = (u-2*g)//4-1
            assert g*comb(b+w, w) <= u*u//4
            assert 0 < 2*g*r <= p <= comb(3*(u-2*g)//4, 2)
            assert max(2*g*u, 18*(k*u//128)) + p <= k*h
            assert p + ((k+31)//32)*u + 4*(k*u//32) <= k*h
            assert 16*(comb(u-h, 2)-p+16) > 2*u*u
    print("Eight parameter checks passed at the two target scales.")


if __name__ == "__main__":
    witness()
    scales()
