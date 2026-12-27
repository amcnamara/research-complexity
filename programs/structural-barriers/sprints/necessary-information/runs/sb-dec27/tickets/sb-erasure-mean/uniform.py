"""Finite checks for the comparison via odd dependencies and a favorable first share."""
from itertools import combinations, combinations_with_replacement
from math import comb, prod
from fractions import Fraction as F
from functools import reduce
from operator import xor
from counts import rank_law, span


def circuits(d):
    forms = list(range(1,1<<d))
    bad = 0
    odd = set()
    for h in range(3, min(len(forms), d+1)+1, 2):
        for q in combinations(forms,h):
            if not reduce(xor,q) and span(q)==h-1:
                odd.add(sum(1<<(x-1) for x in q))
    flags = [sum(1<<(u-1) for u in forms if (y & u).bit_count() % 2)
             for y in range(1<<d)]
    for demand in range(1<<len(forms)):
        good = sum((s & demand)==demand for s in flags)
        loses = good * (1<<demand.bit_count()) < 1<<d
        assert loses == any((q & demand)==q for q in odd)
        assert loses == (good==0)
        bad += loses
    print("dimension, circuits, incompatible sets", d, len(odd), bad)


def meeting(n, a, b):
    return sum(F(comb(a,j)*comb(n-a,b-j)*2**j,comb(n,b))
               for j in range(min(a,b)+1))


def first(k, mu, a, b, c, hit):
    """Lower bound from (4) with one additional receiver of size c."""
    d = max(1,k-mu)
    assert mu<a<=b<=c
    assert c-mu-int(hit)>=d or d==1
    rho = rank_law(mu,k)[k-d]
    w = F(1) if d==1 and hit else rank_law(c-mu-int(hit),d)[d]
    # Probability the two restrictions have rank d-1 with equal hyperplane.
    agree = prod(rank_law(m-mu-1,d)[d-1] for m in (a,b))/(2**d-1)
    actual = rho*agree*w/4
    estimate = w * (2**k-1) / (64*2**(a+b-mu))
    assert actual >= (4 if mu==0 else 1)*estimate


def coefficients():
    checks=0
    for n in range(2,16):
        for a in range(n+1):
            for b in range(n+1):
                assert meeting(n,a,b) <= (1+F(a,n))**b
                if a*b:
                    exact = F(a*comb(n-a,b-1),comb(n,b))
                    assert exact >= F(a*b,n)*(1-F((a-1)*(b-1),n-1))
    for k in range(2,9):
        for a,b,c in combinations_with_replacement(range(k,k+5),3):
            for mu in range(a):
                for hit in (False,True):
                    if max(1,k-mu)>1 and c-mu-int(hit)<k-mu:
                        continue
                    first(k,mu,a,b,c,hit)
                    checks+=1
    print("intersection bounds through N=15, first positive part tests", checks)


def thresholds():
    for k in (1,2,5,8,32,128):
        for l in (3,4,10,16,128):
            n = 2**32*l*l*(k+l)**2
            m = 64*(k+l+(n-1).bit_length())
            assert n>=4096*l*l*m*m
            assert F(2048*l**3*m,6*(n-8*l*m)) <= F(1,256)
            assert 2**(m//8) >= 512*4**l*n**6*l**3*4**k
            assert n//2>2*l+8+2*l.bit_length()+k
    print("thirty threshold checks")


if __name__ == "__main__":
    for d in range(1,5):
        circuits(d)
    coefficients()
    thresholds()
