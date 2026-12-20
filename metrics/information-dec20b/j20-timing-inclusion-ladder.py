"""Finite checks for the independent request anchor and the flag examples."""
from fractions import Fraction as F
from itertools import product
from math import log2, isclose
from random import Random

def chain(length):
    # Counts with denominator equal to the number of output points.
    sizes = [16] + [4]*(length-1)
    cells = list(product(product(range(2), repeat=length),
                         product(*(range(k) for k in sizes))))
    n = len(cells)
    count = 0
    for i, size in enumerate(sizes):
        sums = [0]*n
        for b in (range(2) if i else [None]):
            for j in range(size):
                row = []
                for t, (g, y) in enumerate(cells):
                    ratio = 1 if i == 0 else 2*int(g[i-1] == b)
                    if g[i]:
                        ratio *= size*int(y[i] == j)
                    sums[t] += ratio
                    row.append(ratio)
                assert sum(row) == n
                weighted = [r*(r.bit_length()-1) for r in row]
                assert sum(weighted) == 2*n
                for k in range(length):
                    signs = [2*g[k]-1 for g, _ in cells]
                    mean = sum(z*r for z, r in zip(signs, row))
                    variation = sum(z*w for z, w in zip(signs, weighted))
                    assert mean == (n*(2*b-1) if i == k+1 else 0)
                    assert variation - 2*mean == ((2 if i == 0 else 1)*n if i == k else 0)
                count += n
        assert set(sums) == {size*(1 if i == 0 else 2)}
    return count

def scales():
    count = 0
    for length in range(1, 10):
        for j in range(2, 20):
            h = F(1,j)
            s = h**(2**length-1)
            a = [h**(2**i-1) for i in range(length)]
            assert a[-1]**2 == s/h
            for u,v in zip(a,a[1:]):
                assert s*u*u == a[-1]**2*v
            assert (s*h)**(2**length-1) == s**(2**length)
            count += 1
    return count

def mean(p, rows):
    return [sum(px*rx for px,rx in zip(p, col)) for col in zip(*rows)]

def info(p, rows):
    out = mean(p, rows)
    return sum(px*v*log2(v/o) for px,row in zip(p,rows)
               for v,o in zip(row,out) if px*v)

def probes():
    # Rows of a finite symmetric channel. Vary off the optimizer by
    # changing the input weights. Include support zeros, rare rows and
    # an absent row while keeping the reference output positive.
    rng = Random(35982)
    for k in range(1000):
        n = 3+k%5
        row = [1, 1] + [rng.randrange(4) for _ in range(n-2)]
        row = [v/sum(row) for v in row]
        rows = [row[i:]+row[:i] for i in range(n)]
        p = [rng.uniform(0.2,1) for _ in range(n)]
        p[-1] = (0,1e-11,0.4)[k%3]
        p = [x/sum(p) for x in p]
        out = mean(p,rows)
        z = [rng.uniform(-1,1) for _ in range(n)]
        t = [sum(v*w for v,w in zip(r,z)) for r in rows]
        cost = sum(px*u*u for px,u in zip(p,t))
        linear = sum(px*v*(w-u)*log2(v/o) for px,r,u in zip(p,rows,t)
                     for v,w,o in zip(r,z,out) if v)
        tilted = []
        for a in [-.25,.25]:
            mat = [[v*(1+a*(w-u)) for v,w in zip(r,z)] for r,u in zip(rows,t)]
            assert all(abs(sum(r)-1)<1e-13 for r in mat)
            tilted.append(mat)
            residual = info(p,mat)-info(p,rows)-a*linear
            proposal = sum(px*v*(d*log2(d/b)+(b-d)*log2(2.718281828459045))
                           for px,r,u in zip(p,rows,t) for v,w in zip(r,z)
                           for d,b in [(1+a*(w-u),1+a*w)])
            assert -1e-12 <= residual <= proposal+1e-12 <= cost/8+2e-12
        assert all(isclose(v,(s+d)/2) for r,r1,r2 in zip(rows,*tilted)
                   for v,s,d in zip(r,r1,r2))
    return 2000

if __name__ == '__main__':
    print("row cells",sum(chain(k) for k in range(1,4)))
    print("exact power controls",scales())
    print("centered perturbations",probes())
