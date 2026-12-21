"""Exact hostile controls for the supervisor's quartic influence converse."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def star(pinned):
    # On free sites tanh(J) has absolute entry 2/7 along each spoke.
    # The central row sum exceeds 1, but 6*(2/7)^2 < 1.
    u = F(2, 7)
    d = 1 / (1 - 6*u*u)
    sites = range(7)
    D = [[d * u**((i != 0)+(j != 0)) + int(i == j != 0)
          for j in sites] for i in sites]
    assert 6*u > 1 and 6*u*u < 1
    for i, j in product(sites, repeat=2):
        assert D[i][j] - u*sum(D[k][j] for k in sites if bool(k) != bool(i)) == (i == j)
    words = [x+(pinned,) for x in product((-1, 1), repeat=7)]
    # Pin a hub coupled to every site, including the surviving star center.
    weights = [prod(7+2*(-1)**i*x[0]*x[i] for i in range(1, 7))
               * prod(9+8*x[i]*x[7] for i in sites)
               * prod(5+(-1)**i*4*x[i] for i in sites) for x in words]
    def avg(f):
        return F(sum(w*f(x) for w, x in zip(weights, words)), sum(weights))
    means = [avg(lambda x: x[i]) for i in sites]
    # Each term in the derivative has degree at most three, including
    # contributions from coordinates fixed at a leaf.
    checks = 0
    for k in range(4):
        for edge in combinations(range(8), k):
            for i in sites:
                cov = avg(lambda x: (x[i]-means[i])*prod(x[j] for j in edge))
                assert abs(cov) <= sum(D[i][j] for j in edge if j != 7)
                checks += 1
    return checks


def hadamard(n):
    # J is a quarter of a normalized symmetric Walsh matrix off diagonal.
    h = [[(-1)**((i & j).bit_count()) for j in range(n)] for i in range(n)]
    assert all(sum(a*b for a,b in zip(h[i], h[j])) == n*(i == j)
               for i, j in product(range(n), repeat=2))
    # Signed width 1/2 at n=64, but absolute conditional comparison fails.
    t = F(1, 32)
    assert n == 64 and (n-1)*(t-t**3) > 1
    return n*n


if __name__ == '__main__':
    print('exact conditional covariance tests', star(-1)+star(1))
    print('signed Gram entries', hadamard(64))
