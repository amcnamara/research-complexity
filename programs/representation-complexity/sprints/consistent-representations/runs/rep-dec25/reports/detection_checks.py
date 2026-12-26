"""Numerical controls for the thinned-count inequalities. Python 3, no dependencies."""

from math import comb, fsum, log, log1p
from itertools import product


def binomial(s, theta):
    return [comb(s, j) * theta**j * (1 - theta)**(s-j) for j in range(s+1)]


def entropy(p):
    return -fsum(x * log(x) for x in p if x)


def check_tilt():
    total = 0
    for theta, mu, s in product([2**-20, 1/1024, 1/64, 1/8],
                                 [2**-16, 0.125, 0.99, 1., 1.125, 2., 10., 255.],
                                 [1, 2, 3, 8, 32, 63, 127, 128, 129, 200, 255, 256, 450]):
        actual = fsum(p * log1p(-2*theta + 2*y/mu)
                      for y, p in enumerate(binomial(s, theta)))
        u = s / max(mu, 1)
        bound = log1p(-2*theta) + theta*u/(1+u/8)*log1p(2*(1+u/8))
        assert actual >= bound - 1e-11
        if u >= 128:
            assert bound >= 2*theta*log(u) - 1e-11
        if mu >= 1:
            assert actual >= 2*theta*log(s/mu) - 8*theta*s/mu**2 - 1e-11
        total += 1
    return total


def check_row(weights, theta):
    """Use nested inclusion bits B_i = 1{S>=i}, with a general prior on S."""
    k = len(weights)-1
    p = [w/sum(weights) for w in weights]
    joint = [[v * x for x in binomial(s, theta)] + [0.]*(k-s)
             for s, v in enumerate(p)]
    out = [fsum(c) for c in zip(*joint)]
    info = entropy(out) - fsum(v*entropy(binomial(s, theta)) for s, v in enumerate(p))
    marginal = 0.
    mu = fsum(i*v for i, v in enumerate(p))
    tail = [0.] * (k+1)
    for i in range(k, 0, -1):
        tail = [a+b for a, b in zip(tail, joint[i])]
        t = fsum(tail)
        other = [max(a-b, 0) for a, b in zip(out, tail)]
        marginal += entropy([t, max(0., 1-t)]) + entropy(out) - entropy(tail+other)
    if theta <= 1/8 and mu:
        target = fsum(v*s*log(s/mu) for s, v in enumerate(p) if s and v)
        tilted = fsum(s*v*log1p(2*y/mu-2*theta)
                      for s, row in enumerate(joint) for y, v in enumerate(row))
        assert info <= -log1p(-theta) + theta*target + 1e-9
        assert 2*theta*target - 1024*theta <= tilted + 1e-9
        assert tilted <= marginal + 1e-9
    if theta >= 0.5:
        half = [fsum(p[s]*comb(s, y)*2.**-s for s in range(y, k+1))
                for y in range(k+1)]
        half_info = entropy(half) - fsum(v*entropy(binomial(s, .5)) for s, v in enumerate(p))
        assert info <= half_info + log(theta/(1-theta)) + 1e-9
    unit = min(log1p(k), -log1p(-theta))
    assert info <= 514*unit + marginal/2 + 1e-9
    return (info - marginal/2) / unit


if __name__ == "__main__":
    print("tilt cases", check_tilt())
    priors = [p for p in product(range(3), repeat=5) if any(p)]
    priors += [[1]*129, [10000]+[0]*127+[1], [1]+[0]*127+[1],
               [1 if i in (1, 2, 64, 128) else 0 for i in range(129)]]
    ratios = [check_row(p, theta) for p in priors
              for theta in (2**-18, .001, .125, .126, .25, .5, .75, .99, 1-2**-18)]
    print("row cases", len(ratios), "largest normalized residual", max(ratios))
