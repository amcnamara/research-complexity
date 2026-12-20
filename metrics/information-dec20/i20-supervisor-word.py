"""Numerical stress test of the binary common-word converse, not its proof."""
from itertools import product
from math import exp, log, log1p, sqrt

def entropy(x):
    return -x*log(x)-(1-x)*log1p(-x) if 0 < x < 1 else 0.

def logit(x):
    return log(x)-log1p(-x)

def pair(s, t):
    return s*t, s*(1-t), (1-s)*t, (1-s)*(1-t)

def price(e):
    a = sqrt(1-e)
    b = a-1/(3*a)
    c = 1-b
    for i,j in product(range(2), repeat=2):
        p, q = (1., 1/3), (a,c)
        assert sum(abs(x-y) for x,y in zip(pair(p[i],p[j]),pair(q[i],q[j]))) <= 2*e+1e-13
    m = 1/(1+exp((entropy(a)-entropy(c))/(a-c)))
    t = (m-c)/(a-c)
    assert .25 < t < .75
    def info(u,v):
        return entropy(t*u+(1-t)*(1-v))-t*entropy(u)-(1-t)*entropy(v)
    A, B = t*(logit(a)-logit(m)), (1-t)*(logit(m)-logit(c))
    mu = B/a
    lam = (A-mu*b)/(2*a)
    assert 0 < lam and 0 < mu
    C = info(a,b)
    grid = [i/64 for i in range(65)]
    for u,v in product(grid+[a], grid+[b]):
        assert info(u,v) >= C+lam*(u*u-a*a)+mu*(u*v-a*b)-1e-13
    return C/log(2)

if __name__ == '__main__':
    end = 1-((3+sqrt(33))/12)**2
    for i in range(100):
        price(7/16+(end-7/16)*i/100)
    C = price(7999/18000)
    assert .00171512 < C < .00171513
    print(101*66**2, 'tangent checks, bits', C, 'zero price at', end)
