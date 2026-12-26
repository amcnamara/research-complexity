"""Exact checks for laws.md. No graph or circuit evaluation is needed here."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def subsets(items, k=None):
    if k is None:
        for j in range(len(items) + 1):
            yield from subsets(items, j)
    else:
        yield from map(frozenset, combinations(items, k))


def product_law(items, rate):
    return {s: rate**len(s) * (1 - rate)**(len(items) - len(s))
            for s in subsets(items)}


def condition(items, nu, kappa):
    contain = {s: sum(p for i, p in nu.items() if s <= i)
               for s in subsets(items)}
    j = max(contain, key=lambda s: kappa**len(s) * contain[s])
    assert contain[j] * kappa**len(j) >= 1
    rho = {s-j: p/contain[j] for s, p in nu.items() if j <= s}
    for d in subsets(items-j):
        assert sum(p for s, p in rho.items() if d <= s) <= kappa**(-len(d))
    return j, rho


def check_density(items, rho, rate):
    plain = product_law(items, rate)
    forced = Counter()
    for s, p in rho.items():
        for w, q in plain.items():
            forced[w | s] += p*q
    z = {w: sum(p / rate**len(s) for s, p in rho.items() if s <= w)
         for w in plain}
    assert all(forced[w] == p*z[w] for w, p in plain.items())
    assert sum(z[w]*p for w, p in plain.items()) == 1
    second = sum(z[w]**2 * p for w, p in plain.items())
    assert second == sum(p*q / rate**len(s & t)
                         for s, p in rho.items() for t, q in rho.items())
    return z


def all_payoffs(items, nu, j, m, delta, rate, kappa):
    # Test (11) simultaneously on all [0,1] payoffs. Its worst violator
    # would be one on positive coefficients of the difference, zero elsewhere.
    plain = product_law(items, rate)
    coeff = Counter()
    for w, p in plain.items():
        coeff[w | j] += p
        for s, q in nu.items():
            coeff[w | s] -= 2*kappa**m*p*q
    assert sum(max(c, 0) for c in coeff.values()) <= delta/2


def small():
    items = frozenset(range(5))
    challenges = list(subsets(items, 2)) + [frozenset(), frozenset({1})]
    distributions = 0
    for support in combinations(challenges, 3):
        for weights in [(1, 1, 1), (1, 2, 3)]:
            nu = {s: F(n, sum(weights)) for s, n in zip(support, weights)}
            alpha, delta, n, m = F(1, 2), F(1, 2), 2, 2
            for kappa in (F(3, 2), 16*m*n/alpha):
                j, rho = condition(items, nu, kappa)
                small_z = check_density(items-j, rho, alpha/n)
                big_z = check_density(items-j, rho, alpha)
                for t, val in big_z.items():
                    assert all(small_z[w] <= n**(m-len(j)) * val
                               for w in subsets(t))
            all_payoffs(items, nu, j, m, delta, alpha, kappa)
            distributions += 1
    print("exact small distributions", distributions)


def many_residuals():
    # A mandatory singleton plus a random two-subset on l other labels.
    # Symmetry allows literal parameters of (10) and a nonempty residual.
    m, n, delta, alpha = 3, 3, F(1, 4), F(1, 2)
    b, kappa = alpha/n, 16*m*n/alpha
    size = 2 * int(kappa)
    assert kappa**1 * F(2, size) <= 1
    assert kappa**2 / comb(size, 2) <= 1
    # Hence the singleton maximizes (12), including ties.
    def by_count(h, rate):
        return F(comb(h, 2), comb(size, 2)) / rate**2

    thin = [(comb(size, h)*b**h*(1-b)**(size-h), by_count(h, b))
            for h in range(size + 1)]
    assert sum(p*z for p, z in thin) == 1
    assert sum(p*z*z for p, z in thin) <= F(16, 15)
    assert 0 < sum(p for p, z in thin if z < F(1, 2)) <= F(4, 15)
    assert sum(comb(size, h)*alpha**h*(1-alpha)**(size-h)
               * max(0, 1 - 2*kappa**m * by_count(h, alpha))
               for h in range(size + 1)) <= delta/2
    print("conditional two-subsets", comb(size, 2))


if __name__ == "__main__":
    small()
    many_residuals()
