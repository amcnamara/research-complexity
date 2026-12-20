"""Exact simplex filter comparisons and finite compatible partition checks."""
from fractions import Fraction as F
from math import comb,factorial,prod
from itertools import product


def tables(b):
    for a in range(b+1):
        for c in range(b+1-a):
            for d in range(b+1-a-c):
                yield a,c,d,b-a-c-d


def moment(t):
    return F(6*prod(factorial(i) for i in t),factorial(sum(t)+3))


def mixture(t,r):
    # Cell law (1-r)*mu + r*gamma. Gamma is uniform on the 3-simplex.
    mu = tuple(F(w,8) for w in (3,1,1,3))
    ans = 0
    for a in product(*(range(i+1) for i in t)):
        ans += moment(a)*prod(comb(i,j)*r**j*((1-r)*p)**(i-j)
                              for i,j,p in zip(t,a,mu))
    # Include volume contraction r^3. Integrate the multinomial mass.
    return r**3*factorial(sum(t))*ans/prod(factorial(i) for i in t)


def filtercheck(b):
    r=F(1,3)
    n=comb(b+3,3)
    mass=0
    for t in tables(b):
        w=n*mixture(t,r)
        assert n*mixture(t,F(1))==1
        assert 0<=w<=1
        mass+=w
    assert mass==n*r**3
    return n


def compatible():
    # BSC with a fair tag. A feasible pattern has the same class
    # multiplicities in the two observations. Enumerate all sign arrays.
    parts=[p for p in product(range(4),repeat=4)
           if all(q<=1+max(p[:i],default=-1) for i,q in enumerate(p))
           and sorted(p[:2])==sorted(p[2:])]
    centered=ok=0
    for phase in product((-1,1),repeat=8):
        if any(sum((3 if i//2==x else 1)*phase[4*x+i] for i in range(4))
               for x in (0,1)):
            continue
        centered+=1
        ratios=[phase[i]*phase[4+i] for i in range(4)]
        ok+=any(all(p[i]!=p[j] or ratios[i]==ratios[j]
                    for i in range(4) for j in range(i)) for p in parts)
    assert 0<ok<centered
    return len(parts),centered,ok


if __name__=="__main__":
    print("table weights",sum(filtercheck(b) for b in range(1,8)))
    print("partitions, centered, compatible",compatible())
