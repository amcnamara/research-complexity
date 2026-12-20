"""Integer checks for the fixed rotation law, arbitrary cuts and biased bridges."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, pi


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


@cache
def phase(k):
    """(3+4i)^k / 5^k squared, numerator and common denominator."""
    z = (1, 0)
    v = (-7, 24 if k >= 0 else -24)
    j = abs(k)
    while j:
        if j % 2:
            z = mul(z, v)
        v = mul(v, v)
        j //= 2
    return z, 25**abs(k)


def triangle(x, y, den):
    # Twice den times each triangle factor, in the basis 1, sqrt(3).
    v = [(2*den+2*x, 0), (2*den-x, y), (2*den-x, -y)]
    assert all(a >= 0 and a*a >= 3*b*b for a, b in v)
    return v


def word_and_cuts(n):
    budget = Counter()
    cells = 0
    for word in product((-1, 1), repeat=n):
        x, y = 1, 0
        for s in word:
            x, y = mul((3, 4*s), (x, y))
        (c, _), den = phase(sum(word))
        assert c*25**n == (x*x-y*y)*den
        for out in (-1, 1):
            direct = F(2*den+out*c, 4*den)
            quantum = F((2+out)*x*x+(2-out)*y*y, 4*25**n)
            assert direct == quantum > 0
            budget[word] += quantum
            for subset in product((0, 1), repeat=n):
                # The side containing the final sign is right.
                i = sum(a*b for a, b in zip(word, subset))
                (l, t), u = phase(i)
                (h, j), v = phase(sum(word)-i)
                left = triangle(l, t, u)
                right = triangle(out*h, -out*j, v)
                r0 = r1 = 0
                for (a, b), (d, e) in zip(left, right):
                    r0 += a*d+3*b*e
                    r1 += b*d+a*e
                assert r1 == 0 and F(r0, 24*u*v) == direct
                cells += 1
    assert all(t == 1 for t in budget.values())
    return cells


def bridge(w, seed):
    b = w*w
    modes = set()
    checks = 0
    for i in range(w):
        dist = Counter({(i, 0): F(1)})
        for t in range(b):
            nex = Counter()
            for (state, j), weight in dist.items():
                weights = {(s, k): (seed+3*t+5*state+k+7*s+state*k*t) % 11
                           for s in range(2) for k in range(w)}
                total = sum(weights.values())
                for (s, k), a in weights.items():
                    nex[k, j+s] += weight*F(a, total)
            dist = nex
        assert sum(dist.values()) == 1
        for k in range(w):
            p = [dist[k, j] for j in range(b+1)]
            total = sum(p)
            if not total:
                continue
            modes.add(p.index(max(p)))
            for harmonic in range(1, 6):
                x = y = F(0)
                for j, mass in enumerate(p):
                    (a, c), den = phase((2*j-b)*harmonic)
                    x += mass*F(a, den)
                    y += mass*F(c, den)
                delta = F(1, 25**(2*b*harmonic))
                assert x*x+y*y <= total**2-delta*total*(total-max(p))
                checks += 1
    assert sum(comb(b, j) for j in modes) < 2**b
    return checks


def error(n):
    num = 0
    for k in range(n+1):
        (x, _), d = phase(2*k-n)
        num += comb(n, k)*abs(x)*(25**n//d)
    return F(num, 4*50**n)


if __name__ == "__main__":
    print("cut cells", sum(word_and_cuts(n) for n in range(1, 8)))
    print("bridge modes", sum(bridge(w, i) for w in range(1, 5) for i in range(12)))
    for n in (32, 256, 1024):
        print(n, "fair terminal TV", float(error(n)), "limit", 1/(2*pi))
    # Periodic example z=i: counts differing by two collide in each segment.
    assert all((1j)**(2*j-8) == (1j)**(2*(j+2)-8) for j in range(7))
