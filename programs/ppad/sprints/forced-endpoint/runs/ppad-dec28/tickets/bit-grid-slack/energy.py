"""Exact small controls for energy.md. No fitting of coefficients."""
from fractions import Fraction as F
from math import comb, prod


def nodes():
    eta = F(1, 3)
    B = 32
    for d in range(1, 26):
        points = [1+B*j*j for j in range(d+1)]
        weights = [prod(F(t, t-s) for t in points if t != s) for s in points]
        for j in range(d+1):
            assert sum(a*s**j for a, s in zip(weights, points)) == int(j == 0)
        assert eta*sum(map(abs, weights)) < 1-eta
    print("Endpoint interpolation through degree 25 passed")


def subsets(s):
    t = s
    while True:
        yield t
        if not t:
            return
        t = (t-1) & s


def diff(table, s, x):
    return sum((-1)**(s ^ t).bit_count() * table[(x & ~s) | t] for t in subsets(s))


def energy(p):
    n = 6
    cube = range(1 << n)
    weights = [p**x.bit_count() * (1-p)**(n-x.bit_count()) for x in cube]
    table = [F((13*x*x + 9*x + 7) % 43 - 19, 7) for x in cube]
    # Use the centred but unnormalized basis. Divide squared correlations
    # by the squared basis norm before applying the derivative factor.
    left = right = F(0)
    for s in cube:
        j = s.bit_count()
        variance = p*(1-p)
        inner = sum(weights[x] * table[x] * prod(((x >> i) & 1)-p
                    for i in range(n) if (s >> i) & 1) for x in cube)
        right += inner**2 / variance**j * (1 + 1/variance)**j
        for x in cube:
            left += weights[x] * diff(table, s, x)**2
    assert left == right
    for x in cube:
        t = (7*x+11) % (1 << n)
        assert sum((-1)**(x & a).bit_count() * diff(table, a, x)
                   for a in subsets(t)) == table[x ^ t]
    print(f"p={p}: weighted derivative identity and adaptive flips passed")


def shells():
    for m in range(4, 49):
        for t in range((m+3)//4, m//2+1):
            p = F(m-t, m)
            hyper = [F(comb(t, u)*comb(m-t, u), comb(m, t)) for u in range(t+1)]
            coin = [comb(t, u)*p**u*(1-p)**(t-u) for u in range(t+1)]
            for law in (hyper, coin):
                assert sum(law) == 1
                assert sum(u*x for u, x in enumerate(law)) == t*p
            for u in range(t):
                assert hyper[u+1]/hyper[u] == F((t-u)*(m-t-u), (u+1)**2)
            for i, j in ((0, 1), (1, 1), (1, 0), (2, 1)):
                if i > t:
                    continue
                mean = sum(hyper[u] * F(comb(t-u, i)*comb(u, j),
                                         comb(t, i)*comb(m-t, j)) for u in range(t+1))
                assert mean == F(comb(t, i+j), comb(m, i+j))
    print("Matching and slice shell probabilities through 48 positions passed")


def bad_rounding():
    for n in range(5, 21):
        real = [1+F(s**4, 16)-F(1, 32) for s in range(n+1)]
        grid = list(map(round, real))
        assert {abs(u-v) for u, v in zip(real, grid)} == {F(1, 32)}
        for j in (5, n):
            def delta(v):
                return sum((-1)**(j-s)*comb(j, s)*v[s] for s in range(j+1))
            assert delta(real) == 0
            assert delta(grid) == -F((-2)**(j-1), 16)
    print("A degree-four input rounds to full degree from 5 to 20 bits")


if __name__ == "__main__":
    nodes()
    for p in (F(1, 4), F(1, 2), F(2, 3), F(3, 4)):
        energy(p)
    shells()
    bad_rounding()
