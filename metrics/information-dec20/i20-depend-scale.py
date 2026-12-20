"""Exact checks using the 128th powers of the damped weights.

The raw weights are multiplied by 3^r to keep them integral. 0..3
are even triples, 4..7 odd. A center specifies a favored odd triple.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


def raw(x, center):
    return prod(5 if a < 4 else 11 if a == b else 3 for a,b in zip(x,center))


def adjusted_power(w, target):
    return F(w**128 * min(w,target), max(w,target))


def clipped(x, centers, cap):
    w = max(raw(x,c) for c in centers)
    assert cap >= 5**len(x)
    while w > cap:
        assert w % 11 == 0
        w = w//11*3
    return w


def test(r, centers, cap, target):
    powers = {}
    for x in product(range(8), repeat=r):
        w = clipped(x,centers,cap)
        p = adjusted_power(w,target)
        assert p <= cap**128
        assert p <= max(adjusted_power(raw(x,c),target) for c in centers)
        powers[x] = p
    tested = 0
    types = set()
    for i in range(r):
        for z in product(range(8),repeat=r-1):
            xs = [z[:i]+(a,)+z[i:] for a in range(8)]
            w = [clipped(x,centers,cap) for x in xs]
            v = [powers[x] for x in xs]
            assert all(5*u == 11*w[0] or 5*u == 3*w[0] for u in w[4:])
            j = sum(5*u == 11*w[0] for u in w[4:])
            types.add(j)
            # Compare the two parity products via exact 128th powers.
            ev, od = prod(v[:4]), prod(v[4:])
            a,b = (ev,od) if j <= 1 else (od,ev)
            assert a*16**128 >= b*25**128
            # Max-normalizer bound from the damping factors.
            assert min(w)*64 >= 3*sum(w)
            assert min(v)*28**128 >= (sum(w)**128)*max(p/u**128 for p,u in zip(v,w))
            tested += 1
    return tested, types


def large(r, bits):
    # At multiples of 40 the multinomial mean is itself a mode.
    # t = bits * log(2), replace exp(2), exp(4) by 8, 64.
    assert r % 40 == 0
    n = r//40
    target = 5**(20*n) * 11**(11*n) * 3**(9*n)
    mean = 5**r
    cap = target << (512*bits+3)
    denominator = mean << (516*bits+6)
    assert cap >= mean and target >= 2*denominator
    assert (2*(r+1)**2+1)*4 <= 1 << (3*bits)
    # M ≥ target/(2 denominator), so the upper bound is at most
    # 8(r+1)^2 2^(1028 bits+9).
    assert 2*cap*denominator == (target*mean) << (1028*bits+10)


if __name__ == "__main__":
    count, outcomes = 0, set()
    for r in range(1,4):
        for size in range(1,5):
            centers = [tuple(4+(i+j)%4 for i in range(r)) for j in range(size)]
            centers.append(centers[0])
            for cap in (5**r,7**r,11**r):
                for target in (3**r,5**r,7**r,11**r):
                    n, types = test(r, centers, cap, target)
                    count += n
                    outcomes.update(types)
    assert outcomes == set(range(5))
    print("conditional rows and enhanced counts:", count, sorted(outcomes))
    for r,bits in [(400000,64), (800000,128)]:
        large(r,bits)
        print("large parameter check:", r, bits)
