"""Exact checks for geometric tail bounds and oriented rare overlap."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def tail(n, k, strict):
    edge = k*k*n
    j = isqrt(edge)
    j += (strict or j*j < edge)
    j += j % 2
    assert n % 2 == 0 and j < n
    length = isqrt(n//k)//2
    assert length > 0
    # The first length terms are within the retained strip.
    a = (n+j)//2
    weights = [comb(n,a)]
    for i in range(a,n):
        weights.append(weights[-1]*(n-i)//(i+1))
    r = lambda h: F(n-h,n+h+2)
    lo, hi = r(j+2*(length-1)), r(j)
    assert weights[0]*(1-lo**length)/(1-lo) <= sum(weights[:length])
    assert sum(weights) <= weights[0]/(1-hi)
    assert sum(weights[length:]) <= weights[0]*hi**length/(1-hi)
    assert sum(weights) == 2**n - sum(comb(n,i) for i in range(a)) if n < 200 else True
    return sum(weights)


def pooled():
    # Two opposite dominant sections. Each contains a leaking weak atom.
    # Retain only columns 0,1 and reverse their order in the second section.
    target = (1,2,0,2,1,0)
    cases = 0
    for proposal in product(range(4), repeat=6):
        h = sum(min(a,b) for a,b in zip(target,proposal))
        if not h:
            continue
        m = sum(proposal)
        p = [F(1,3),F(2,3),F(0)]
        q = [F(proposal[i]+proposal[j],m) for i,j in [(0,4),(1,3),(2,5)]]
        assert sum(min(a,b) for a,b in zip(p,q)) >= F(h,max(m,sum(target)))
        cases += 1
    return cases


if __name__ == "__main__":
    sizes = sorted(set([2**i for i in range(7,14)]+[s*s for s in range(10,67,4)]))
    ties = 0
    for n in sizes:
        k = next(k for k in range(2,40) if (n+4*k).bit_length()-1 == k)
        delta = tail(n,k,False)-tail(n,k,True)
        if isqrt(k*k*n)**2 == k*k*n:
            assert delta == comb(n,(n+isqrt(k*k*n))//2)
            ties += 1
        else:
            assert delta == 0
    print("sizes",len(sizes),"ties",ties,"positive pooled comparisons",pooled())
