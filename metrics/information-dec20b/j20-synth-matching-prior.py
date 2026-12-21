"""Exact two-way channel arithmetic for weak coin blocks."""
from fractions import Fraction as F
from itertools import product
from math import ceil, comb


def check_block(b):
    s = b/(2-b)
    size = ceil(1/b**2)
    z = (1+s)/2
    cost = 0
    for k in range(size+1):
        m = abs(2*k-size)
        q = 1+2*ceil(3*s*m)
        p = F(sum(comb(q,i)*31**(q-i) for i in range(q//2+1, q+1)), 32**q)
        ratio = ((1+s)/(1-s))**m
        err = 1/(1+ratio)
        assert p <= err <= F(1, 2)
        mix = (1-2*err)/(1-2*p)
        assert 0 <= mix <= 1 and mix*p+(1-mix)/2 == err
        plus = z**k*(1-z)**(size-k)
        minus = (1-z)**k*z**(size-k)
        assert (1-err)*(plus+minus) == max(plus, minus)
        assert m or plus == minus
        cost += comb(size,k)*plus*q
    assert cost <= 18
    for sign in (-1, 1):
        assert b/2+(1-b/2)*sign*s == (0 if sign == -1 else b)
    return size+1


def check_forward():
    c = 0
    for u,v in product(range(17), repeat=2):
        p0,p1,e = F(u,1024),1-F(v,1024),F(1,32)
        w = (1-2*e)/(p1-p0)
        a = e-w*p0
        assert 0 <= a <= a+w <= 1
        assert a+w*p1 == 1-e
        c += 1
    return c


def check_cache():
    c = 0
    for size in (4,9,16):
        for history in product(range(5), repeat=5):
            used = blocks = extra = 0
            for demand in history:
                buy = max(0, ceil(F(demand-extra, size)))
                extra += size*buy-demand
                used += demand
                blocks += buy
                assert 0 <= extra < size and blocks == ceil(F(used, size))
            c += 1
    return c


if __name__ == "__main__":
    cases = sum(check_block(F(k,21)) for k in range(1,11))
    print(cases, "counts,", check_forward(), "forward channels,",
          check_cache(), "cache paths passed")
