"""Exact signed-shell controls for j20-supervisor-flag.md."""
from fractions import Fraction as F
from math import comb


def law(n, x):
    return [comb(n, a)*((1+x)/2)**a*((1-x)/2)**(n-a) for a in range(n+1)]


def act(columns, v):
    return [sum(x*y for x, y in zip(row, v)) for row in zip(*columns)]


def noise(n, d):
    p = (1+d)/2
    return [[sum(comb(a, j)*comb(n-a, b-j)*p**(n-a-b+2*j)*(1-p)**(a+b-2*j)
                 for j in range(max(0, a+b-n), min(a,b)+1))
             for b in range(n+1)] for a in range(n+1)]


def test(n):
    T = noise(n, F(1,2))
    inv = noise(n, F(2))
    for a, col in enumerate(inv):
        assert sum(map(abs,col)) == 2**n
        assert act(T,col) == [int(i==a) for i in range(n+1)]
    steps = (n-1).bit_length()
    smooth = noise(n, F(1,2**((steps+1)//2)))
    for col in smooth:
        assert sum(x*x/y for x,y in zip(col,law(n,F(0)))) < 3
    for ell in range(1,min(n,6)+1):
        sources = [law(n, F(1,2)+F(a,4*ell)) for a in range(ell+1)]
        u = [sum((-1)**a*comb(ell,a)*x for a,x in enumerate(row))/2**ell
             for row in zip(*sources)]
        for k in range(ell):
            assert sum(x*comb(a,k) for a,x in enumerate(u)) == 0
        term = u
        v = [0]*(n+1)
        for _ in range(steps):
            v = [x+y for x,y in zip(v,term)]
            term = [-n*x for x in act(T,term)]
        assert sum(v) == 0 and any(v)
        assert [x+n*y for x,y in zip(v,act(T,v))] == [x-y for x,y in zip(u,term)]
        assert sum(map(abs,term))**2 <= 2*n**(2*steps-ell)
    return min(n,6)


if __name__ == "__main__":
    print(sum(test(n) for n in range(2,21)), "signed telescopes")
    print(sum(n+1 for n in range(2,21)), "inverse and smoothing columns")
