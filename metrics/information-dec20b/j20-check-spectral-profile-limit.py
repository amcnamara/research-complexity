"""Finite controls for the two strict shrinkage thresholds. No random seed."""
from math import erf, log1p, sqrt
import numpy as np


def interval(x, r):
    return (erf((r-x)/sqrt(2)) + erf((r+x)/sqrt(2)))/2


def strips():
    checked = 0
    for c in (.001, .25, 3, 37):
        for v in (.003, .25, .8, .999):
            q = c * v
            b = c / (1+q)
            radius = sqrt(log1p(q)/q)
            base = interval(0, radius)
            for h in (-20., -3., 0., .6, 20.):
                for shift in (-50., -3., -.1, 0., .5, 3., 50., -b*v*h):
                    assert interval((shift+b*v*h)/sqrt(v), radius) <= base + 1e-14
                    for z in (-100., -.5, .1, 2., 100.):
                        lr = (log1p(q) - c*(h+z)**2 + b*h*h
                              + 2*b*h*z + b*b*v*h*h)/2
                        strip = (log1p(q) - c*(z+b*v*h)**2)/2
                        assert abs(lr-strip) < 1.e-9
                        checked += 1
    print("strip and log-ratio checks", checked)


def adversary():
    # Orthogonal head and tail projectors use the same physical spins.
    words = np.array([[1. if i & (1 << j) else -1. for j in range(12)]
                      for i in range(4096)])
    x, y = words[:, :6], words[:, 6:]
    h = sqrt(.75)*x.sum(1)*y.sum(1)/6
    z = sqrt(.25/5)*((x*y).sum(1)-x.sum(1)*y.sum(1)/6)
    p = np.exp(-1.5*(h+z)**2)
    p /= p.sum()
    m = len(p)
    u = np.ones(m)/m
    # Aligned spikes, a wide diffuse component, opposite scores, and a rare label.
    pi = np.array([.31, .18, .3, .209999, .000001])
    scores = np.array([800*(h+z), -800*(h+z), .2*z, -h+z, 10*h-100*z])
    laws = np.exp(scores-scores.max(1)[:, None])
    laws /= laws.sum(1)[:, None]
    q = pi @ laws
    best = 0.
    checks = 0
    for L in (1.5, 2., 3., 3.5):
        heavy = pi >= np.exp(-L)
        good = np.max(laws[heavy], axis=0) <= np.exp(2*L)*u
        assert np.any(~good) and np.any(good)
        assert u[~good].sum() <= np.exp(-L)
        for delta in (.0001, .001, .01, .1):
            sub = laws**(1-delta)*u**delta
            power = pi @ sub
            power += (1-power.sum())*u
            # Select the most damaging test on the entire word, allowing randomization.
            excess = np.maximum(p-power, 0.).sum()
            old = np.maximum(p-q, 0.).sum()
            assert excess <= old+p[~good].sum()+pi[~heavy].sum()+2*L*delta+1.e-12
            # Pointwise domination controls the charge for *every* common channel.
            gap = (1-2*L*delta)*(pi[heavy] @ laws[heavy, :]) - power
            assert gap[good].max() <= 1.e-14
            checks += int(good.sum())
            best = max(best, np.abs(q-power).sum()/2)
    print("domination checks", checks, "largest change in proposal TV", round(best, 7))


if __name__ == "__main__":
    strips()
    adversary()
