"""Finite checks of complementary degree, interpolation, and the signed sine test."""
from fractions import Fraction as F
from math import exp, sqrt, sin
from itertools import product
from collections import defaultdict
from random import Random


def cheb(t, k):
    a, b = t*0+1, t
    for _ in range(k):
        a,b = b, 2*t*b-a
    return (-1)**((k-1)//2)*a


def gain(x):
    return (3*x-x*x*x)/2


def exact(m, k):
    # Averages over pair products, varying parity, with one extra sign.
    vals = [gain(cheb(F(m-2*j,m),k)) for j in range(m+1)]
    assert max(map(abs,vals)) <= 1
    original = vals
    for _ in range(3*k+1):
        vals = [a-b for a,b in zip(vals,vals[1:])]
    assert not any(vals)
    n = 2*m+1
    if n <= 13:
        a = [F(0) for _ in range(1 << n)]
        for w in range(len(a)):
            j = sum(((w >> i) ^ (w >> (m+i))) & 1 for i in range(m))
            a[w] = 1+F((-1)**w.bit_count(),2)*original[j]
        for i in range(n):
            for w in range(len(a)):
                if not (w >> i)&1:
                    v=w ^ (1<<i)
                    a[w],a[v]=a[w]+a[v],a[w]-a[v]
        assert a[0] == 2**n
        assert all(not a[s] for s in range(1,len(a)) if s.bit_count() < n-6*k)
        assert any(a[s] for s in range(len(a)) if s.bit_count() == n-6*k)
    return len(original)


def score(m):
    k = 2*int(3*sqrt(m)/2)+1
    prob = 1.
    v = val = 0.
    for j in range(m//2,-1,-1):
        u = (m-2*j)/m
        wt = prob if not u else 2*prob
        val += wt * gain(cheb(u,k))*sin(3*sqrt(m)*u)
        v += wt
        prob *= j/(m+1-j)
    print(m, k, "gap diagnostic", round((val/(2*v)-exp(-4.5))/2,7))
    assert (val/(2*v)-exp(-4.5))/2 > 1/8


def histogram(b,m,d):
    rng = Random(20261221)
    terms = [(rng.choice([-1,1]), rng.sample(range(b*m),d)) for _ in range(13)]
    sums = defaultdict(int)
    den = defaultdict(int)
    for x in product(range(1<<b),repeat=m):
        val=0
        for c,indices in terms:
            val+=c*(-1)**sum(x[i//b]>>(i%b) & 1 for i in indices)
        hist=tuple(x.count(i) for i in range(1<<b))
        sums[hist]+=val
        den[hist]+=1
    tested=0
    v=[F(sums[h],13*den[h]) for h in sums]
    assert all(abs(x)<=1 for x in v)
    for a in range(1<<b):
        for z in range(a):
            for h in den:
                if h[z] or h[a]<=d:
                    continue
                seq=[]
                for j in range(h[a]+1):
                    g=list(h)
                    g[a]-=j
                    g[z]+=j
                    g=tuple(g)
                    seq.append(F(sums[g],den[g]))
                for _ in range(d+1):
                    seq=[x-y for x,y in zip(seq,seq[1:])]
                assert not any(seq)
                tested+=1
    return tested


if __name__ == "__main__":
    print("exact grid entries",sum(exact(m,k) for k in (1,3,5,7)
                                   for m in range(3*k+1,3*k+12)))
    print("histogram lines",sum(histogram(2,7,d) for d in range(1,6)))
    for m in (1024,4096,16384):
        score(m)
