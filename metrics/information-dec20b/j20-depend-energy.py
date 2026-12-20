"""Exact checks of energy pinning and the surviving single move. Python 3.13."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod
from random import Random

rng = Random(4422)


def masks(d, h):
    # Three exterior blocks. Multiple bits of a monomial may use the same block.
    n = 3*d
    bits = range(n)
    rows = {s: rng.randint(-7,7) for s in combinations(bits,h)}
    total = sum(a*a for a in rows.values())
    tests = cells = 0
    p = F(1,5)
    r = p/(1-p)
    for _ in range(6):
        x = [rng.choice([1,1,0]) for j in bits]
        grouped = defaultdict(int)
        for s,a in rows.items():
            grouped[frozenset(j//d for j in s)] += a*prod(x[j] for j in s)
        assert sum(t*t for t in grouped.values()) <= 2**(d*h)*total
        expect = variance = 0
        for flags in product((0,1), repeat=3):
            free = {j for j,b in enumerate(flags) if b}
            prob = p**len(free) * (1-p)**(3-len(free))
            residual = sum(v*(-r)**len(B-free) for B,v in grouped.items())
            expect += prob*residual
            variance += prob*residual**2
            remainder = 0
            for s,a in rows.items():
                B = {j//d for j in s}
                coefficient = a*(1-(-r)**len(B-free))
                deg = sum(j//d in free for j in s)
                assert not coefficient or deg<h
                remainder += coefficient * prod(x[j] for j in s)
                tests += 1
            assert remainder + residual == sum(grouped.values())
            cells += 1
        assert expect == 0
        assert variance == sum(v*v*r**len(B) for B,v in grouped.items())
    print("d,h",d,h,"monomial restrictions",tests,"word masks",cells)


def moves(d):
    # Strict upper triangles act on the last basis vector as the height.
    # Products of two or more differences of weight >= d kill that vector.
    eye = tuple(tuple(int(i == j) for j in range(d+1)) for i in range(d+1))
    def add(a,b,s=1):
        return tuple(tuple(x+s*y for x,y in zip(r,t)) for r,t in zip(a,b))
    def mul(a,b):
        return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
    def inverse(a):
        x = eye
        for _ in range(d):
            x = add(eye,mul(add(eye,a,-1),x))
        assert mul(a,x) == mul(x,a) == eye
        return x
    full = 2**d-1
    G = {}
    D = {}
    for s in sorted(range(1,full+1),key=lambda t: (t.bit_count(), t)):
        h = s.bit_count()
        D[s] = tuple(tuple(rng.randint(-8,8) if j-i>=h+int(j==d) else
                           (17 if (h,i,j)==(d,0,d) else 0) for j in range(d+1))
                     for i in range(d+1))
        a,prev = eye,eye
        for t in G:
            if (s&t)==t:
                a = add(a,D[t])
                prev = mul(prev,G[t])
        G[s] = mul(inverse(prev),add(a,D[s]))
    assert any(mul(G[i],G[j]) != mul(G[j],G[i]) for i,j in combinations(G,2))
    for sign in (-1,1):
        g = G[full] if sign>0 else inverse(G[full])
        cur = eye
        for k in range(1,21):
            cur = mul(cur,g)
            assert cur == add(eye,D[full],sign*k)
    print("ordered moves",d,len(G),"positive and negative powers",40)


def count_cells(d):
    for n in range(d,3*d+1):
        weights = [-(k-n//2)**d for k in range(n+1)]
        assert all(sum((-1)**(d-j)*comb(d,j)*weights[k+j] for j in range(d+1))
                   == -factorial(d) for k in range(n-d+1))
    print("count cells",d,2*d+1)


if __name__=="__main__":
    for d in (4,6):
        for h in range(1,d):
            masks(d,h)
        moves(d)
        count_cells(d)
