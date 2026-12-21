"""Controls for (3)–(7). Run with python3.13 -B and assertions enabled."""
from fractions import Fraction as Q
from itertools import product
from math import asin, ceil, exp, expm1, fsum, log1p, prod, sqrt


def subsets():
    total = 0
    alphabet = (Q(0), Q(1, 31), Q(1, 2))
    for qs in product(alphabet, repeat=4):
        for m in (2, 3, 5, 9):
            a = Q(1, m)
            fixed = Q(0)
            fresh = Q(0)
            for bits in product((0, 1), repeat=4):
                prob = a ** sum(bits) * (1-a) ** (4-sum(bits))
                zero = prod(1-q*b for q, b in zip(qs, bits))
                fixed += prob * zero ** m
                fresh += prob * zero
            assert fixed == prod(1-a*(1-(1-q)**m) for q in qs)
            assert fixed >= fresh**m
            assert (fixed == fresh**m) == (sum(qs) == 0)
            total += 1
    return total


def c(d, g):
    return 2/g*(d + expm1(-g*d)/g)


def q(d, g, p):
    v = 4*asin(sqrt(p))**2
    r = 2*v/(g+sqrt(g*g-4*v))
    w = r/(g-2*r)
    return (-expm1(-d*r)-w*(exp(-d*r)-exp(-d*(g-r))))/2


def mixed():
    ratios = {g: c(1, g)/c(2, g) for g in (1, 2)}
    rho = ratios[1]/ratios[2]
    assert ratios[1] < 0.35 < ratios[2] < 1
    transforms, inverses = 0, 0
    for k in (4, 6, 8, 10, 12):
        n = 10**k
        for g in (1, 2):
            # Half the mass at the cap. Fill the rest sparsely at two scales.
            groups = [(10**(k//2)//2, 10**(-k//2), g),
                      (n//4, 1/n, 3-g), (n//8, 2/n, g)]
            assert sum(size for size, _, _ in groups) <= n
            assert fsum(size*p for size, p, _ in groups) == 1

            def A(d, s, only=0):
                return fsum(-size*expm1(-s*c(d, j)*p)/s
                            for size, p, j in groups if only in (0, j))

            def exact(d, s):
                m = round(s)
                return fsum(-size*log1p(expm1(m*log1p(-q(d, j, p)))/m)
                            for size, p, j in groups)

            for t in (sqrt(n), n/9, 2*n):
                term, gain = t, 1
                estimate = 0
                estimated_cost = 0
                while term >= n**(1/3):
                    for d, s in ((2, term), (1, term/ratios[2])):
                        diff = abs(exact(d, s)-A(d, s))
                        assert diff < 20*(1/s+1/sqrt(n))
                        assert 0 <= exact(d, s) < 8
                        estimated_cost += d*round(s)*ceil(sqrt(n/s))
                        transforms += 1
                    estimate += gain*(A(2, term)-A(1, term/ratios[2])/ratios[2])
                    term *= rho
                    gain *= rho
                assert abs(estimate + gain*A(2, term, 1)-A(2, t, 1)) < 1e-12
                assert abs(estimate-A(2, t, 1)) <= c(2, 1)*n**(1/3)/t
                assert estimated_cost < 120*(t+sqrt(t*n))
                inverses += 1
    return transforms, inverses


if __name__ == "__main__":
    print("exact mask laws", subsets(), "transform and inversion checks", mixed())
