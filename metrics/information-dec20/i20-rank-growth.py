"""Exact finite stencil checks and integer bounds for the growth proof."""

from fractions import Fraction as F
from itertools import product, combinations

GRID = tuple(product(range(-2, 3), repeat=4))


def target(h):
    u = h[:2] + (1,)
    v = h[2:] + (1,)
    return (sum((u[i]**2 + u[i-1]**2)*v[i]**2 for i in range(3))
            - 2*sum(u[i]*u[j]*v[i]*v[j] for i, j in combinations(range(3), 2)))


def mixed_stencil(i, j):
    coeff = {-1: 1, 0: -2, 1: 1}
    return {tuple(x*(s == i) + y*(s == j) for s in range(4)):
            F(coeff[x]*coeff[y], 4) for x, y in product(coeff, repeat=2)}


def check_stencils():
    assert len(GRID) == 625
    assert 0 == min(map(target, GRID)) and max(map(target, GRID)) <= 192
    signs = {(x, y, x, y): F(x*y, 4) for x, y in product((-1, 1), repeat=2)}
    assert all(target(h) == 0 for h in signs)
    chosen = {(0, 3), (1, 2), (0, 1), (2, 3)}
    for deg in range(3):
        for indices in product(range(4), repeat=deg):
            def monomial(p):
                result = 1
                for i in indices:
                    result *= p[i]
                return result
            assert sum(w*monomial(p) for p, w in signs.items()) == (tuple(sorted(indices)) in chosen)
    for i, j in chosen:
        s = mixed_stencil(i, j)
        assert sum(map(abs, s.values())) == 4
        assert sum(w*target(p) for p, w in s.items()) == ((i, j) == (0, 3))
    for i in range(4):
        coeff = (1, -4, 6, -4, 1)
        assert sum(map(abs, coeff)) <= 24
        assert sum(c*target(tuple((k-2)*(i == j) for j in range(4)))
                   for k, c in enumerate(coeff)) == 0
    assert 82*F(1, 4096) < 1
    print("625 points, four mixed and four pure stencils, 21 ordered sign monomials")


def check_bounds(n):
    # Use r <= n uniformly, no need for n to be a perfect fourth power.
    k = 512*n
    m = 32*k
    length = 6*m + 3
    assert 4*8*k == m
    assert 81**2 + 2*(2+m)*n <= 2**16*m*n
    assert 16 + (m*n).bit_length() <= m//4
    assert 2**16*m*n <= 2**(32*n)
    assert 2*7**(4*n+1)+1 <= 2**(18*n)
    assert 6**3 * 2**(16*n) * 2**(77*n*3) < 2**(256*n)
    assert 2*27*16*625*n*2**(18*n)*2 < 2**(77*n)
    assert 8*n*2**(256*n) * 2**(200*n) <= 6*2**k
    assert min(8*k, 4*k-6, 200*n-5) >= 16 and 3*F(1, 2**16) < F(1, 4096)
    # Exponents after the TV loss from the selected submatrix.
    assert 4*length <= 2**m
    assert 2*(1+m+10*length)+m <= 124*m <= 2**21*n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check_stencils()
    for n in range(1, 257):
        check_bounds(n)
    print("256 exponent and constant checks")
