"""Exact Walsh and clipping tests with floating characteristic functions."""
from fractions import Fraction as F
from math import comb, cos, sqrt, exp, log1p
from itertools import product


def corr(m, sigma):
    a = 1/sqrt(2*m)
    x = cos(a)**(4*m)
    y = cos(2*a)**m
    return exp(-sigma*sigma)*(x-y)/4


def check_corr(m, sigma):
    mu = exp(-sigma*sigma/2)*cos(1/sqrt(2*m))**(2*m)
    expectation = 0
    for k, l in product(range(m+1), repeat=2):
        u = (2*k+2*l-2*m)/sqrt(2*m)
        v = (2*k-2*l)/sqrt(2*m)
        expectation += comb(m,k)*comb(m,l)/4**m * (
            (exp(-sigma*sigma/2)*cos(u)-mu) *
            (mu-exp(-sigma*sigma/2)*cos(v))/4)
    assert abs(expectation-corr(m,sigma)) < 1e-12


def check_walsh(d):
    # Unnormalized Walsh transform of majority.
    vals = [int(2*x.bit_count()>d) for x in range(2**d)]
    for i in range(d):
        for j in range(2**d):
            if not j & (1 << i):
                k = j + (1 << i)
                vals[j],vals[k] = vals[j]+vals[k],vals[j]-vals[k]
    assert vals[0] == 2**(d-1)
    assert max(map(abs, vals[1:])) == comb(d-1, (d-1)//2)
    return len(vals)-1


def check_clip(d, theta, cap):
    vs = [((1+theta)**k*(1-theta)**(d-k), F(comb(d,k),2**d)) for k in range(d+1)]
    assert sum(x*p for x,p in vs) == 1
    chi = sum(x*x*p for x,p in vs)
    assert chi == (1+theta**2)**d
    keep = sum(min(x,cap)*p for x,p in vs)
    assert 1-keep <= chi/cap
    assert sum(abs(x-min(x,cap)/keep)*p for x,p in vs) <= 2*(1-keep)


def test_posterior(weights):
    # Merge all excess cells to all deficit cells proportionally.
    q = [F(x,sum(weights)) for x in weights]
    p = [F(1,3)]*3
    excess = [max(a-b,0) for a,b in zip(q,p)]
    defect = [max(b-a,0) for a,b in zip(q,p)]
    tv = sum(excess)
    h = [[min(q[i],p[i])*int(i==j)+(excess[i]*defect[j]/tv if tv else 0)
          for j in range(3)] for i in range(3)]
    assert list(map(sum,h)) == q
    assert list(map(sum,zip(*h))) == p
    assert 1-sum(h[i][i] for i in range(3)) == tv


if __name__ == "__main__":
    for m,sigma in product(range(1,25), (0.25,0.5,1.,2.)):
        check_corr(m,sigma)
    for sigma in (0.25,0.5,1.,2.):
        c = exp(-1-sigma**2)/16
        for m in (32,64,128,256,512):
            theta = corr(m,sigma)
            d = 2*int(8*(m/c)**2)+1
            assert 15 < d*theta**2 < 17
            assert d*log1p(theta**2)<17
    print("96 cosine comparisons, 20 growing-dimension thresholds")
    print("nonconstant Walsh coefficients:",sum(check_walsh(d) for d in range(1,16,2)))
    for d,t,L in product(range(1,20,2),range(1,8), (2,5,12,20)):
        check_clip(d,F(t,8),L)
    for w in product(range(7),repeat=3):
        if sum(w):
            test_posterior(w)
    print("280 rational clips and 342 exact cell adjustments")
