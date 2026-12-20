"""Exact selector and affine checks, then floating-point mixture tests."""
from fractions import Fraction as F
from math import acos, pi, sin, cos, sqrt, ceil
from functools import lru_cache
from itertools import product
from random import Random


def exact(rank,k,d):
    x = 1-2*F(rank,k)
    v,t = F(1),x
    for _ in range(d-1):
        v,t = t, 2*x*t-v
    if rank == 0:
        return 1
    return ((1-t)/(d*d*(1-x)))**2


def tails():
    count = 0
    for k in list(range(1,36))+[47,64,95,128]:
        d = ceil(4*sqrt(k))
        assert exact(0,k,d)==1
        total = F()
        for i in range(1,k+1):
            a = exact(i,k,d)
            assert 0 <= a <= F(k*k,i*i*d**4)
            total += a
            count += 1
        assert total <= F(2*k*k,d**4)
    return count


def affine():
    count = 0
    for a,b in product(range(8),repeat=2):
        for c in range(4):
            active = [x for x in range(8)
                      if (x&a).bit_count()%2 + 2*((x&b).bit_count()%2)==c]
            abssum = sum(abs(sum((-1)**(x&y).bit_count() for x in active))
                         for y in range(8))
            assert abssum == (8 if active else 0)
            count += 1
    return count


def kernel(angle,d):
    den = d*sin(angle/2)
    return 1.0 if abs(den)<1e-13 else (sin(d*angle/2)/den)**4


def jack(k,z,d):
    # Symmetric equispaced quadrature of the fourth-power kernel. This
    # gives an explicit polynomial on the scalar interval for each grid.
    n = 8*d
    grid = [2*pi*i/n for i in range(n)]
    vals = [(1+(k-1)*sin(u/2)**2)**z for u in grid]
    mass = sum(kernel(u,d) for u in grid)

    @lru_cache(None)
    def evaluate(x):
        a = acos(max(-1,min(1,1-2*(x-1)/(k-1))))
        return sum(kernel(a-u,d)*v for u,v in zip(grid,vals))/mass
    return evaluate


def probe():
    random = Random(307)
    count = 0
    worst = 0
    for k in (2,4,9,16,25,64):
        d = ceil(16*sqrt(k))
        rows = [[1]*k,[0]*k,[10**(-i*4) for i in range(k)],
                [1]+[1e-100]*(k-1)]
        rows += [[random.choice((0,1,2,11,1e-40,5e40))
                  for _ in range(k)] for _ in range(22)]
        for y in (0,.3,1,-2):
            z = .5+1j*y
            p = jack(k,z,d)
            for row in rows:
                hatsum = 0j
                for j,w in enumerate(row):
                    if not w:
                        continue
                    rank = sum((v,-i)>(w,-j) for i,v in enumerate(row))
                    x = sum(min(1,v/w) for v in row)
                    assert abs(p(x)-x**z) < .05
                    hatsum += w**z * kernel(acos(1-2*rank/k),d) * p(x)
                total = sum(row)
                if total:
                    error = abs(hatsum-total**z)/sqrt(total)
                    assert error < .051
                    worst = max(worst,error)
                else:
                    assert hatsum==0
                count += 1
    return count,worst


if __name__ == '__main__':
    print("rational selectors, affine tests",tails(),affine())
    print("mixture tests, max relative error",probe())
