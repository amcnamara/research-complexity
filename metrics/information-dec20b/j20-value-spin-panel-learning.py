"""Exact inclusion, local Hermite change and floor checks for partial observations."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial


def masks():
    tested = 0
    for n in range(4, 11):
        triples = tuple(combinations(range(n), 3))
        for k in range(3, n+1):
            panels = tuple(combinations(range(n), k))
            counts = Counter(e for panel in panels for e in combinations(panel, 3))
            p = F(comb(k, 3), comb(n, 3))
            for e in triples:
                assert F(counts[e], len(panels))/p == 1
                assert F(counts[e], len(panels))/p**2 == 1/p
                tested += 1
    return tested


def hermite(r, a):
    return (1, a, a*a-1, a**3-3*a)[r]


def normal(k):
    return 0 if k % 2 else (factorial(k)//(2**(k//2)*factorial(k//2)))


def polynomial(r, a, b):
    # Monomials of H_r(a X + b Y) in two independent normals.
    out = {}
    for i in range(r+1):
        out[i, r-i] = comb(r, i)*a**i*b**(r-i)
    if r == 2:
        out[0, 0] = -1
    if r == 3:
        out[1, 0], out[0, 1] = -3*a, -3*b
    for x, y in product(range(-2, 3), repeat=2):
        assert sum(v*x**i*y**j for (i, j), v in out.items()) == hermite(r, a*x+b*y)
    return out


def chaos():
    count = 0
    for k in range(1, 17):
        tau, sigma = F(k*k-1, k*k+1), F(2*k, k*k+1)
        for r in (1, 2, 3):
            terms = polynomial(r, tau, sigma)
            for ij, v in polynomial(r, 1, 0).items():
                terms[ij] -= v
            moment = sum(v*w*normal(i+s)*normal(j+t)
                         for (i, j), v in terms.items() for (s, t), w in terms.items())
            assert moment == 2*(1-tau**r)*factorial(r)
            count += 1
    return count


def floor():
    count = 0
    for row in product(range(9), repeat=4):
        if not sum(row):
            continue
        f = [F(4*z, sum(row)) for z in row]
        lifted = [max(z, F(1, 2)) for z in f]
        mass = sum(lifted)/4
        ref = [z/mass for z in lifted]
        assert min(ref) >= F(1, 3)
        assert sum((a-b)**2 for a, b in zip(f, ref)) <= 4*sum(z < F(1, 2) for z in f)
        g = f[::-1]
        assert sum((a-b)**2/b for a, b in zip(g, ref)) <= 3*sum((a-b)**2 for a, b in zip(g, ref))
        count += 1
    return count


if __name__ == "__main__":
    print("triple inclusions", masks())
    print("Hermite contractions", chaos())
    print("floored references", floor())
