"""Finite checks of occupancy dominance, sampling and exponent comparisons."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb


def partitions(n, b, low=0):
    if b == 1:
        if n >= low:
            yield (n,)
        return
    for v in range(low, n//b+1):
        for rest in partitions(n-v, b-1, v):
            yield (v,)+rest


def balanced(n, b):
    v, r = divmod(n, b)
    return (v,)*(b-r)+(v+1,)*r


@lru_cache(None)
def occupancy(loads, top):
    # Exact number of subsets by draw count and occupied bins.
    counts = {(0, 0): 1}
    for a in loads:
        new = defaultdict(int)
        for (w, k), mult in counts.items():
            for j in range(min(a, top-w)+1):
                new[w+j, k+int(j > 0)] += mult*comb(a, j)
        counts = new
    tails = []
    for w in range(top+1):
        total = 0
        for k in range(min(len(loads), w), -1, -1):
            total += counts.get((w, k), 0)
            tails.append(total)
        assert total == comb(sum(loads), w)
    return tails


def transfers():
    tested = 0
    for n in range(2, 16):
        for b in range(2, 7):
            ideal = occupancy(balanced(n, b), n)
            for loads in partitions(n, b):
                actual = occupancy(loads, n)
                assert all(x <= y for x, y in zip(actual, ideal))
                if loads[-1] >= loads[0]+2:
                    after = tuple(sorted((loads[0]+1, loads[-1]-1)+loads[1:-1]))
                    better = occupancy(after, n)
                    assert all(x <= y for x, y in zip(actual, better))
                    tested += 1
    return tested


def probabilities():
    checks = nonvacuous = 0
    for n, d in [(64, 16), (87, 21), (113, 27), (189, 45), (256, 80)]:
        w = d//2
        rounds = w-(d+3)//4
        assert 8*rounds >= d
        for b in range(w-d//8, n//4+1):
            tail = occupancy(balanced(n, b), w)
            for s in range(d//8+1):
                if b < w-s:
                    continue
                pr = F(tail[-1-(w-s)], comb(n, w))
                upper = 2**s*(1-F(d, 64*b))**rounds
                assert 0 < pr <= upper
                nonvacuous += upper < 1
                checks += 1
    return checks, nonvacuous


def exponents():
    gamma, sigma, k, a = F(2, 5), F(12, 25), F(3, 4), F(1, 20)
    demand = (a+2*k-1-sigma)/2
    j = 16
    assert 1-2*gamma < sigma < 1-gamma
    assert 2*k > 1+sigma and k+2*a < sigma+gamma
    assert j*a == k+a and 5*k < 2+3*sigma+gamma
    guv = a-k/j
    kt = (j*a-k)/(j+1)
    assert kt < guv < a/2 < demand < a
    return demand, guv, kt


if __name__ == "__main__":
    print("single transfers checked", transfers())
    print("tail checks, including bounds below one", *probabilities())
    print("required strict lower endpoint, GUV, KT", *exponents())
