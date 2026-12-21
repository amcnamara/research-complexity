"""Exact rational controls for the tilt comparison on five spins. Python 3.13."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random


def check():
    r = Random(761)
    sites = range(5)
    words = list(product((-1, 1), repeat=5))
    pairs = list(combinations(sites, 2))
    # tanh |J| = 1/20. Four incident interactions cost <= 4/19 < 1/4.
    # D=(I-C)^(-1) for C with all off-diagonal entries 1/20.
    off = Q(1, 20)/((1-Q(4, 20))*(1+Q(1, 20)))
    count = 0
    for case in range(12):
        a = {e: r.choice((-1, 1))*r.randint(1, 8) for e in combinations(sites, 4)}
        signs = {e: r.choice((-1, 1)) for e in pairs}
        odds = [r.randint(1, 5) for _ in sites]
        odds[0] = 2**(20*case)
        weights = [prod(odds[i] for i in sites if x[i] == 1) *
                   prod(20 + signs[i, j]*x[i]*x[j] for i, j in pairs) for x in words]
        p = [Q(w, sum(weights)) for w in weights]
        mean = [sum(q*x[i] for q, x in zip(p, words)) for i in sites]

        def deriv(z, *indices):
            return sum(c*prod(z[k] for k in e if k not in indices)
                       for e, c in a.items() if all(k in e for k in indices))

        bound = max(sum(max(abs(deriv(x, i, j)) for j in sites if i != j)
                        for i in sites) for x in words)
        bias = sum(q*deriv(x) for q, x in zip(p, words))-deriv(mean)
        total = 0
        for t, factor in [(Q(0), 1), (Q(1, 2), 4), (Q(1), 1)]:
            z = [[m+t*(xi-m) for xi, m in zip(x, mean)] for x in words]
            for i in sites:
                cov = sum(q*(x[i]-mean[i])*deriv(y, i)
                          for q, x, y in zip(p, words, z))
                upper = t*off*sum(q*abs(deriv(y, i, j))
                                  for q, y in zip(p, z) for j in sites if i != j)
                assert abs(cov) <= upper
                total += factor*cov
                count += 1
        assert total / 6 == bias  # exact integral of the cubic derivative
        assert 6*abs(bias) <= bound
    print(count, "covariance checks and 12 integrated inequalities passed")


if __name__ == "__main__":
    check()
