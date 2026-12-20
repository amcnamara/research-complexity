"""Finite checks on the six-letter row and the critical product."""
from fractions import Fraction as F
from itertools import product
from math import erf, log, sqrt
import numpy as np


def statistic():
    p = {0: F(2,7), 1: F(4,7), -1: F(1,7)}
    f = {0: F(-2), 1: F(1,2), -1: F(2)}
    assert all(13*w*w == 8+3*w+4*f[w] for w in p)
    assert sum(p[w]*f[w] for w in p) == 0
    assert sum(p[w]*f[w]**2 for w in p) == F(13,7)


def fields():
    l = log(2)
    w = list(product([-1,1],[-1,0,1]))
    f = np.array([2.**(-x*y) if y else -2 for x,y in w])
    grid = [-100,-2,-l,-.1,0,.1,l,2,100]
    count = 0
    for A, a, b, c, extra in product((.001,1,16,1e5),grid,grid,grid,(0,.125,24)):
        d = c*c/A+extra
        score = np.array([a*x+b*y+c*x*y+d*y*y/2 for x,y in w])
        q = np.exp(score-score.max())
        q /= q.sum()
        bound = .4*l*l/(8+l*l)*min(sum(q[:3]),sum(q[3:]))/(1+A)
        assert q@f >= bound-1e-12
        for start in (0,3):
            logits = score[start:start+3]
            r = np.exp(logits-logits.max())
            r /= r.sum()
            assert r@f[start:start+3] >= -1e-12
        count += 1
    return count


def convolution(x,n):
    # For a row tilted by f, the sum of 2*f+4 is sufficient.
    row = np.array([2.,4.,1.])/7*np.exp(np.array([-2.,.5,2.])*x)
    poly = np.zeros(8*n+1)
    poly[[0,5,8]] = row/row.sum()
    return np.fft.ifft(np.fft.fft(poly)**n).real


def critical(tau):
    l = log(2)
    limit = erf(l*l/(sqrt(182)*tau))
    errors = []
    for n in (64, 256, 1024, 4096):
        A = tau*sqrt(n)
        c = 2*l/(1+sqrt(1+6*l/(13*A)))
        d = c*c/A
        assert abs(c+3*d/26-l)<1e-14
        for v,f in ((-1,2),(0,-2),(1,.5)):
            assert abs(c*v+d*v*v/2-l*v-4*d/13-2*d*f/13)<1e-13
        tv = .5*np.abs(convolution(0,n)-convolution(2*d/13,n)).sum()
        errors.append(tv)
    print("tau",tau,"n=64..4096",*(round(v,6) for v in errors),"limit",round(limit,6))
    assert abs(errors[-1]-limit) < .02


if __name__ == '__main__':
    statistic()
    print(fields(),"tilted field checks")
    for t in (.1,.25,1,4):
        critical(t)
