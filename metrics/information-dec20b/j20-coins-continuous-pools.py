"""Independent finite controls for continuous-pool acquisition."""
from fractions import Fraction as Q
from itertools import product
from math import asin, exp, expm1, fsum, log, log1p, prod, sqrt


def mixed():
    count = 0
    for seats in product(((Q(0), Q(0)), (Q(2, 7), Q(1, 3)),
                          (Q(1, 3), Q(2, 7))), repeat=3):
        for j, k in ((1, 0), (0, 1), (1, 1), (2, 1), (2, 2)):
            m, L = 3, 2
            a = Q(1, L*m)
            expected = 0
            for mask in product((0, 1), repeat=3):
                pr = a**sum(mask)*(1-a)**(3-sum(mask))
                q1 = prod(1-w*p[0] for w, p in zip(mask, seats))
                q2 = prod(1-w*p[1] for w, p in zip(mask, seats))
                expected += pr*(q1**j*q2**k)**m
            assert expected == prod(1-a+a*((1-u)**j*(1-v)**k)**m
                                    for u, v in seats)
            count += 1

    def hit(x, y):
        return 1-prod(1-Q(1, 5)*(1-(1-u)*(1-v)) for u, v in zip(x, y))

    # Matching marginal response lists can have different joint emptiness.
    x = (Q(1, 7), Q(3, 7))
    y = (Q(1, 3), Q(1, 2))
    assert hit(x, y) != hit(x, y[::-1])
    return count


def c(g, d):
    return 2*(d+expm1(-g*d)/g)/g


def q(p, g, d):
    a = 4*asin(sqrt(p))**2
    r = 2*a/(g+sqrt(g*g-4*a))
    return -(expm1(-d*r)+r/(g-2*r)*(exp(-d*r)-exp(-d*(g-r))))/2


def controls():
    slopes = [c(1+i/1000, 1)/c(1+i/1000, 2) for i in range(1001)]
    assert all(a < b for a, b in zip(slopes, slopes[1:]))
    tests = 0
    for n in (10**4, 10**6, 10**8, 10**10):
        cap = round(sqrt(n))
        # All probabilities correlated with damping, including an interior band.
        groups = [(cap//2, 1/cap, 1), (n//4, 1/n, 2)]
        groups.extend((n//100, 5/n, 1.15+0.15*i) for i in range(5))
        assert abs(fsum(N*p for N, p, _ in groups)-1) < 1e-13
        assert sum(N for N, _, _ in groups) <= n
        for s in (cap+0.25, n/11, n*1.5):
            m = round(s)
            for L in (2, 7, 20, 100):
                for j, k in ((1, 0), (0, L), (L, 1), (L, L)):
                    logs, terms = [], []
                    for N, p, g in groups:
                        logzero = m*(j*log1p(-q(p, g, 1))+k*log1p(-q(p, g, 2)))
                        logs.append(N*log1p(expm1(logzero)/(L*m)))
                        terms.append(-N*expm1(-s*p*(j*c(g, 1)+k*c(g, 2)))/s)
                    assert -16 <= fsum(logs) <= 0
                    assert abs(-L*fsum(logs)-fsum(terms)) < 25*L/sqrt(n)
                    tests += 1
    return tests


def fit():
    # Exact finite grid transport via cumulative sums, anchored at index zero.
    vectors = [v for v in product(range(6), repeat=4) if sum(v) == 5]
    for x, y in product(vectors, repeat=2):
        w = sum(abs(sum(x[:j])-sum(y[:j])) for j in range(1, 4))
        assert w <= sum(j*abs(x[j]-y[j]) for j in range(4))
    return len(vectors)**2


if __name__ == "__main__":
    print("mixed laws", mixed(), "transforms", controls(), "grid pairs", fit())
