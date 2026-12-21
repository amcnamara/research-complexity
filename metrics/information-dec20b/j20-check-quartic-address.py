"""Exact finite checks of the independent moment and product bounds."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod


def radii():
    # Extract exact moments from the cumulants of a noncentral chi-square
    # plus constant. Include completely imaginary starts on moving boundaries.
    total = 0
    for m in (1, 2, 4, 8, 16):
        n = 2**m
        for a in (F(0), F(1, 7), F(1, 2), F(1)):
            for frac in (F(0), F(1, 3), F(1)):
                for portion in (F(0), F(1, 4), F(1)):
                    start = 24*n*frac
                    imag = start*portion
                    mu = start+n*a
                    kappa = [0, mu]
                    moment = [1, mu]
                    for j in range(2, 2*m+7):
                        kappa.append(factorial(j-1)*(2*a)**(j-1)*(n*a+j*imag))
                        current = sum(comb(j-1, l-1)*kappa[l]*moment[j-l]
                                      for l in range(1, j+1))
                        assert current <= (mu+4*a*(j-1))*moment[-1]
                        assert current <= ((24+a)*n+4*a*(j-1))**j
                        moment.append(current)
                        total += 1
    print("exact radial moments", total)


def products():
    # Integer scale 2 on means and 4^n on product weights.
    n = 5
    edges = list(combinations(range(n), 4))
    weights = [3, -1, 4, -8, 2]

    def f(x):
        return sum(c*prod(x[i] for i in e) for e, c in zip(edges, weights))

    atoms = []
    for x in product((-1, 1), repeat=n):
        gradient = [sum(c*prod(x[j] for j in e if j != i)
                        for e, c in zip(edges, weights) if i in e) for i in range(n)]
        atoms.append((x, f(x), gradient))
    total = 0
    for b in product(range(-2, 3), repeat=n):
        mean = second = charge = 0
        for x, fx, grad in atoms:
            w = prod(2+u*v for u, v in zip(b, x))
            mean += w*fx
            second += w*fx*fx
            charge += w*sum((4-u*u)*g*g for u, g in zip(b, grad))
        assert 16*mean == 4**n*f(b)
        assert 4*(second*4**n-mean**2) <= charge*4**n
        total += 1
    print("exact product tests", total)


if __name__ == "__main__":
    radii()
    products()
