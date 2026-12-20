"""Finite private testing checks. Python standard library, exact fractions."""
from fractions import Fraction as F
from itertools import product
from math import prod, comb


def priors(L):
    # Rational interpolation nodes instead of asymptotic Chebyshev extrema.
    xs = [1000*(j*j+1) for j in range(L)]
    h = {1: F(1)}
    for x in xs:
        h[x] = -prod(F(1-y, x-y) for y in xs if y != x)
    assert sum(h.values()) == 0
    norm = sum(v for v in h.values() if v > 0)
    pair = []
    for sign in (1, -1):
        law = {x: sign*w/(norm*x) for x, w in h.items() if sign*w > 0}
        law[0] = 1-sum(law.values())
        assert min(law.values()) >= 0
        assert sum(x*w for x, w in law.items()) == 1
        pair.append(law)
    for j in range(L+1):
        a, b = (sum(w*x**j for x, w in law.items()) for law in pair)
        assert a == b
    return xs[-1], pair


def lower():
    leaves = 0
    for L in range(2, 7):
        B, laws = priors(L)
        n = L+3
        S = 32*B
        r = F(2*B, S-2*B)
        gaps = []
        for j in range(n+1):
            a, b = (sum(w*F(x, S+x)**j for x, w in law.items()) for law in laws)
            gap = a-b
            assert abs(gap) <= F(1, 2**L)*r**j
            gaps.append(gap)
        assert gaps[1] != 0  # Normalization disrupts exact cancellation.
        for seed in range(3):
            mass = second = variation = F(0)
            for bits in product((0, 1), repeat=n):
                state = seed
                root = F(1)
                coef = [F(1)]
                for bit in bits:
                    # Baseline bit probability varies with previous replies.
                    p = F(4+state, 10)
                    q = F(6-state, 10)
                    if bit == 0:
                        p, q = 1-p, 1-q
                    d = q/p-1
                    assert abs(d) <= F(1, 2)
                    root *= p
                    coef = [x+d*y for x, y in zip(coef+[0], [0]+coef)]
                    state = (state+1+bit) % 3
                value = sum(a*b for a, b in zip(coef, gaps))
                mass += root
                second += root*value**2
                variation += root*abs(value)
                leaves += 1
            assert mass == 1 and variation**2 <= second
            bound = sum(comb(n, j)*F(1, 4)**j*x*x for j, x in enumerate(gaps))
            assert second <= bound <= F(1, 4**L)*(1+r*r/4)**n
    return leaves


def upper():
    tests = 0
    for p in [(F(1, 3), F(2, 3), F(0)), (F(1, 1000), F(5, 1000), F(994, 1000))]:
        # Bias 1/3 gives local likelihood ratio at most two.
        outcomes = {}
        for signs in product((-1, 1), repeat=3):
            for x in range(3):
                for b in (1, -1):
                    z = tuple(3*b*t for t in signs)
                    outcomes[z] = outcomes.get(z, 0)+p[x]*F(3+b*signs[x], 48)
        assert sum(outcomes.values()) == 1
        for T in range(1, 4):
            for i, j in product(range(3), repeat=2):
                if i == j:
                    continue
                m0 = m1 = cross = F(0)
                for obs in product(outcomes, repeat=T):
                    mass = prod(outcomes[z] for z in obs)
                    u, v = (F(sum(z[idx] for z in obs), T) for idx in (i, j))
                    m0 += mass*u
                    m1 += mass*v
                    cross += mass*u*v
                assert m0 == p[i] and m1 == p[j]
                for a, b in product(range(6), repeat=2):
                    h = min(a, b)
                    moment = cross**h*m0**(a-h)*m1**(b-h)
                    assert moment == p[i]**a*p[j]**b*(1-F(1, T))**h
                    tests += 1
    return tests


if __name__ == "__main__":
    print(lower(), "adaptive leaves and", upper(), "mixed powers")
