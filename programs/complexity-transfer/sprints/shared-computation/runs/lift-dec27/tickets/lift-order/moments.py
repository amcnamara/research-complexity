"""Exact arithmetic checks of the one-cluster realization in mass.md."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, isqrt


def binomial_masses(h, p):
    return [comb(h, i)*p**i*(1-p)**(h-i) for i in range(h+1)]


def lagrange(points, j, x):
    ans = F(1)
    for z in points:
        if j != z:
            ans *= F(x-z, j-z)
    return ans


def check_single(h, k, m, w):
    p = F(w, m)
    reference = binomial_masses(h, p)
    # Check every basic distribution of the reduced moment equation.
    best = F(0)
    for points in combinations(range(h+1), k+1):
        if h not in points:
            continue
        weights = [sum(mass * lagrange(points, j, x) for x, mass in enumerate(reference))
                   for j in points]
        if min(weights) < 0:
            continue
        assert sum(weights) == 1
        for j, mass in zip(points, weights):
            assert (m**k * factorial(h) * mass).denominator == 1
            prefix_mass = mass / (comb(h, j) * w**j * (m-w)**(h-j))
            multiplier = m**k * factorial(h)**2 * w**h * (m-w)**h
            assert (prefix_mass * multiplier).denominator == 1
        for t in range(k+1):
            for u in range(t+1):
                atom = sum(mass * comb(h-t, j-u) / comb(h, j)
                           for j, mass in zip(points, weights) if j >= u)
                assert atom / (w**u * (m-w)**(t-u)) == F(1, m**t)
        best = max(best, weights[-1])
    christoffel = sum(comb(h, i) * ((1-p)/p)**i for i in range(k//2+1))
    assert p**h <= best <= min(1 / christoffel, p**k)
    return best


def check_perturbation(h, k, p):
    mu = h*p
    assert k < h and p <= F(1, 2)
    z0, spacing = (0, 1) if mu <= 16*k else (int(mu), isqrt(int(mu/k)))
    nodes = [z0 + i*spacing for i in range(k+1)]
    assert nodes[-1] < h
    weights = [lagrange(nodes, i, h) for i in nodes]
    ref = binomial_masses(h, p)
    # Use the largest nonnegative perturbation in this direction.
    change = min(ref[j]/a for j, a in zip(nodes, weights) if a > 0)
    out = ref.copy()
    out[h] += change
    for j, a in zip(nodes, weights):
        out[j] -= a * change
    assert out[h] > ref[h] and min(out) >= 0
    for t in range(k+1):
        assert sum(weight * comb(i, t) for i, weight in enumerate(out)) == comb(h, t)*p**t


if __name__ == "__main__":
    results = {(h, k, m, w): check_single(h, k, m, w)
               for h in range(2, 9) for k in range(1, h+1)
               for m, w in ((2, 1), (5, 1), (7, 3))}
    assert results[3, 2, 2, 1] == F(1, 4)
    assert results[8, 2, 2, 1] == F(1, 10)
    tests = [(h, k, p) for h in (13, 101, 443) for k in (1, 2, 5, 9)
             for p in (F(1, 100), F(1, 5), F(1, 2))]
    for case in tests:
        check_perturbation(*case)
    print("moment optima, perturbations", len(results), len(tests))
