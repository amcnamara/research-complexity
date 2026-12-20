"""Exact signed-circle harmonic tests with nonuniform block count laws."""
from fractions import Fraction as F
from itertools import product
from math import comb

ONE = (F(1), F(0))
Z = (F(-7, 25), F(24, 25))


def mul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[1]*y[0]+x[0]*y[1]


def power(k):
    u = ONE
    for _ in range(abs(k)):
        u = mul(u, Z)
    return u if k >= 0 else (u[0], -u[1])


def check(b, ell):
    modes = [power(ell*(2*k-b)) for k in range(b+1)]
    gap = min(1-power(2*ell*j)[0] for j in range(1, b+1))
    assert gap >= F(1, 25**(2*ell*b))
    rate = gap/8
    seen = 0
    for omitted in range(b+1):
        # One common list, even if several states share the same mode.
        menu = [k for k in range(b+1) if k != omitted]
        real = discounted = ONE
        for t in range(11):
            mode = menu[(t*t+1) % len(menu)]
            counts = [int((k+t) % 3 == 0) for k in range(b+1)]
            if t == 0:
                counts = [0]*(b+1)
            if t == 1:
                counts = [1]*(b+1)
            counts[mode] = max(1, max(counts), t*t)
            assert counts[mode] == max(counts)
            weights = [F(c, sum(counts)) for c in counts]
            phi = tuple(sum(c*u[i] for c, u in zip(weights, modes)) for i in (0, 1))
            psi = tuple(phi[i]-weights[omitted]*rate*modes[omitted][i] for i in (0, 1))
            real = mul(real, phi)
            discounted = mul(discounted, psi)
            assert sum((x-y)**2 for x, y in zip(real, discounted)) <= (2*rate/gap)**2
            seen += 1
    return seen


def fair(n):
    return sum(comb(n, k)*abs(power(2*k-n)[0]) for k in range(n+1))/(4*2**n)


if __name__ == "__main__":
    print("discounted products", sum(check(b, j) for b, j in product((1, 4, 9, 16), (1, 2, 5))))
    print("fair TV", [(n, float(fair(n))) for n in (10, 50, 200)])
