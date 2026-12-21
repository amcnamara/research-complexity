"""Exact causal majorant on an adverse binary tree. Exponential reference only."""
from fractions import Fraction as F
from itertools import product
from functools import cache

bits = (0, 1)


def check(n, tau, tiny):
    count = 2**(n-1)
    assert tiny/count < tau

    def target(y):
        return int(not any(y))

    def signed(a, y):
        if y[0] == 0:
            return (1-tiny)*target(y)
        return tiny/count + tau*(2*y[-1]-1)*(a[1:] == y[:-1])

    @cache
    def demand(a, y):
        if len(y) == n:
            return abs(signed(a, y))
        return max(sum(demand(a+(k,), y+(b,)) for b in bits) for k in bits)

    scale = demand((), ())
    assert scale == 1 - tiny + count*tau
    assert demand((0,), (1,)) == count*tau
    ys = list(product(bits, repeat=n))
    for a in ys:
        assert sum(signed(a,y) for y in ys if y[0]) == tiny
        assert sum(abs(signed(a,y)) for y in ys) <= 1+2*tau

    def visit(a, y, mass):
        assert mass >= demand(a, y)
        if len(a) == n:
            m, p = signed(a,y), target(y)
            # Opposite terminal signs retain a nonnegative split.
            plus, minus = (mass+m)/2, (mass-m)/2
            assert min(plus, minus) >= 0 and plus-minus == m
            return (mass/scale, abs(m-p), abs(mass/scale-p)/2)
        options = []
        for k in bits:
            aa = a+(k,)
            d = [demand(aa,y+(b,)) for b in bits]
            extra = (mass-sum(d))/2
            assert extra >= 0
            v = [visit(aa, y+(b,), d[b]+extra) for b in bits]
            options.append(tuple(map(sum, zip(*v))))
        assert all(x[0] == mass/scale for x in options)
        return tuple(map(max, zip(*options)))

    total, error, tv = visit((), (), scale)
    assert total == 1 and error == tiny + count*tau
    assert tv == count*tau/scale
    assert tv <= (scale-1+error)/scale


if __name__ == "__main__":
    cases = 0
    for depth in (2, 3, 4, 5, 6):
        for k in (10, 192):
            for tiny in (F(0), F(1, 2**(k+211))):
                check(depth, F(1, 2**k), tiny)
                cases += 1
    print(cases, "exact trees with zero or near-zero signed prefixes")
