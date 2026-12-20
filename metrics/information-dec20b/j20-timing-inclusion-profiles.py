"""Finite profile tests. Uses the standard library only."""
from fractions import Fraction as F
from math import log2
from random import Random


def h(p):
    return -p*log2(p)-(1-p)*log2(1-p) if 0 < p < 1 else 0.


def g(p, q):
    out = 0.
    for x, y in zip(*p):
        w = (1-q)*x+q*y
        if w:
            out += w*h(q*y/w)
    return out


def reverse(p, weights):
    center = sum(w*q for w,q in weights)
    return g(p, center)-sum(w*g(p,q) for w,q in weights)


def mixture(p, r, a):
    return tuple(tuple((1-a)*x+a*y for x,y in zip(u,v))
                 for u,v in zip(p,r))


def row(d, rng):
    x = [rng.randrange(12) for _ in range(d)]
    if not sum(x):
        x[0] = 1
    return [v/sum(x) for v in x]


def controls():
    rng = Random(8420990)
    count = 0
    for d in (2, 4, 8, 16, 32):
        for _ in range(256):
            p = row(d,rng),row(d,rng)
            r = row(d,rng),row(d,rng)
            weights = [(w,rng.randrange(33)/32) for w in row(7,rng)]
            a = rng.random()
            avg = mixture(p,r,a)
            x, y, z = (reverse(t,weights) for t in (p,r,avg))
            assert z+1e-12 >= (1-a)*x+a*y
            gap = max(abs(g(p,i/32)-g(r,i/32)) for i in range(33))
            assert max(x,y) <= z+2*gap+4*h(1/32)+1e-12
            for i in range(32):
                assert abs(g(p,(i+1)/32)-g(p,i/32)) <= h(1/32)+1e-12
                count += 1
    print(count, "entropy increments and",count//32,"mixture tests")


def nonconvex():
    p = ((1.,0.), (0.,1.))
    r = p[::-1]
    avg = mixture(p,r,.5)
    assert all(g(p,i/100)==g(r,i/100)==0 for i in range(101))
    weights = ((.5,0.),(.5,1.))
    assert reverse(avg,weights)==1 and reverse(p,weights)==reverse(r,weights)==0
    # Two uninformative observations also have identical profiles,
    # while forward identity information prices are 0 and log2(d).
    for d in (2, 4, 16, 64, 256, 1024):
        peak = [1.]+[0.]*(d-1)
        flat = [1./d]*d
        assert all(abs(g((peak,peak),i/32)-g((flat,flat),i/32)) < 1e-12
                   for i in range(33))
        assert -sum(x*log2(x) for x in flat) == log2(d)
    print("Orientation flip and six equal-profile, different forward prices")


def envelope():
    count = 0
    for i in range(17):
        for j in range(17):
            p, r = F(i,16),F(j,16)
            v = abs(p-r)
            a = max(p,r)/(1+v)
            b = max(1-p,1-r)/(1+v)
            assert a+b == 1
            assert min((1+v)*a-p,(1+v)*a-r,(1+v)*b-1+p,(1+v)*b-1+r) >= 0
            for k in range(1,17):
                D = F(k,17)
                w = v/(D+v)
                assert (1-w)*(1+v)+w*(1-D) == 1 and w*D <= v
                count += 1
    print(count,"rational envelope budgets")


if __name__ == "__main__":
    controls()
    nonconvex()
    envelope()
