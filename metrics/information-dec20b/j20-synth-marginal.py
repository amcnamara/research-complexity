"""Exact two-cell radial TV checks with ties, zero rows and marginal changes."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import erf, sqrt


def average(row):
    return sum(row, F(0))/len(row)


def cost(row, q):
    return average([max(0, a-q) for a in row])


def check(u,v):
    z = (average(u)+average(v))/2
    a,b = ([x/z for x in row] for row in (u,v))
    n = len(a)
    p = average(a)
    assert p+average(b) == 2
    fixed = (cost(a,p)+cost(b,2-p))/2
    candidates = {F(0), F(2), p, *a, *(2-x for x in b)}
    free = min((cost(a,q)+cost(b,2-q))/2 for q in candidates if 0 <= q <= 2)
    # Independent lower bound using the same interval at both cells.
    x = [(sum(a[:j])-p*j)/n for j in range(n+1)]
    y = [(sum(b[:j])-(2-p)*j)/n for j in range(n+1)]
    assert fixed == (max(x)+max(y))/2
    assert free == max(i+j for i,j in zip(x,y))/2
    assert (free==fixed) == any(i==max(x) and j==max(y) for i,j in zip(x,y))
    return free, fixed


if __name__ == "__main__":
    rows = [tuple(reversed(r)) for r in combinations_with_replacement(range(5),3)]
    result = [check(x,y) for x,y in product(rows,repeat=2) if sum(x)+sum(y)>0]
    print(len(result), "profile pairs,",sum(u<v for u,v in result),"strict")
    assert check([11,7,7,7],[9,9,9,5]) == (F(1,16),F(3,32))
    assert check([11,7,7,7],[14,6,6,6]) == (F(9,64),F(9,64))
    for j,k in product(range(1,61),range(41)):
        r,t = j/12,k/10
        f = lambda x: erf(x/sqrt(2))
        assert (f(r+t)+f(r-t))/2 <= f(r)+1e-14
    print("two positive controls, 2460 Gaussian interval comparisons")
