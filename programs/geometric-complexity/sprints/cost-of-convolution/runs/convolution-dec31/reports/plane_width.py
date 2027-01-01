"""Rational checks for radial guards, normalized lift comparison and covers."""
from fractions import Fraction as F
from itertools import product
from math import comb


def rays(k):
    s = F(1, 8 * k * k)
    anchors = list(product([F(-1, 4), F(1, 4)], repeat=2))
    count = 0
    for bits in product(range(2), repeat=k):
        vertices = [(i * (1 + bit * s), i*i * (1 + bit*s))
                    for i, bit in enumerate(bits, 1)]
        for i, bit in enumerate(bits, 1):
            def price(z):
                return (2*i*z[0] - z[1]) / (i*i)
            assert max(map(price, vertices + anchors)) == 1 + bit*s
            for shift in [s/3, 2*s/3]:
                z = (i*(1+shift), i*i*(1+shift))
                if bit:
                    t = (1 + shift) / (1+s)
                    assert 0 < t < 1 and z == tuple(t * y for y in vertices[i-1])
                else:
                    assert price(z) - 1 > s/4
                count += 1
    return count


def compare():
    # Barycentric coordinates sum to one. One row just changes sign.
    trials = 0
    for n in range(3, 11):
        for j in range(2, 18):
            e = F(1, j*j)
            w = [F(1), -F(1)] + [F(1, n-2)] * (n-2)
            a = [F(1), F(1)] + [F(0)] * (n-2)
            b = [1-e, F(1)] + [F(0)] * (n-2)
            dot = lambda x, y: sum(u*v for u, v in zip(x, y))
            assert dot(w, a) == 0 and dot(w, b) < 0
            h = n*n*e
            w2 = [(x + h/n) / (1+h) for x in w]
            assert sum(w2) == 1 and dot(w2, b) >= 0
            assert max(abs(x-y) for x, y in zip(w, w2)) <= 2*h
            trials += 1
    return trials


def count_masks():
    checks = 0
    for k in range(2, 257):
        ball = sum(comb(k, i) for i in range(k//8 + 1))
        assert ball**8 < 2**(5*k)
        for a, b, L in product((0, 1, 6, 35), (1, 8, 100), (0, 3, 10**25)):
            M = a + b + 5
            U = 16*(k*k + 1 + L)
            N = a + 1
            e = F(1, 1024*k*k*U*M**4)
            total = M * e * (1+4*k*k+N+2*L*N**3+b*U)
            assert total < F(1, 32*k*k)
            checks += 1
    return checks


if __name__ == "__main__":
    print("Radial probes", sum(rays(k) for k in range(2, 10)))
    print("Centroid corrections", compare())
    print("Transfer budgets", count_masks())
