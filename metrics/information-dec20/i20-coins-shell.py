"""Exact fixed-count thinning, match count and first-hit controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, perm


def subsets(N, k):
    return [frozenset(u) for u in combinations(range(N), k)]


def value(d, u):
    a = 1
    for i in range(d):
        a *= (2*i in u) - (2*i+1 in u)
    return a


def spectra():
    checks = 0
    for N in range(2, 11):
        for m in range(1, N//2+1):
            base = subsets(N, m)
            for j in range(m, N+1):
                larger = subsets(N, j)
                for d in range(m+1):
                    initial = sum(value(d, u)**2 for u in base)
                    lifted = 0
                    for t in larger:
                        total = sum(value(d, u) for u in combinations(t, m))
                        assert F(total, comb(j, m)) == F(perm(m, d), perm(j, d))*value(d, t)
                        lifted += total**2
                    ratio = F(lifted * len(base), comb(j, m)**2 * len(larger)*initial)
                    predicted = F(perm(m, d)*perm(N-j, d), perm(j, d)*perm(N-m, d))
                    assert ratio == predicted <= F(m*(N-j), j*(N-m))**d
                    checks += 1
    return checks


def count_entropy():
    checks = 0
    # Conditional independent Bernoulli products. At least half of the
    # tested indicators have success probabilities in [1/4, 3/4].
    for n in range(1, 45):
        for k in range((n+1)//2, n+1):
            p = [1]
            for i in range(n):
                w = (1+i%3) if i < k else 4*(i % 2)
                p = [(4-w)*x+w*y for x, y in zip(p+[0], [0]+p)]
            assert sum(p) == 4**n
            assert n * max(p)**2 <= 4 * 16**n
            checks += 1
    return checks


def obstruction():
    # One label. First candidate 000. Every input with exactly one zero
    # agrees on decoding exactly when the zero site is the unique reveal.
    words = list(product(range(4), repeat=3))
    cases = 0
    for x in words:
        if x.count(0) != 1:
            continue
        chosen = next(u for u in words if all(a != b for a, b in zip(x, u)))
        for i in range(3):
            decoded = next(u for u in words if u[i] != x[i])
            assert (decoded == chosen) == (x[i] == 0)
            if x[i] != 0:
                assert any(decoded[j] == x[j] for j in range(3) if j != i)
            cases += 1
    return cases


if __name__ == "__main__":
    print("Harmonic thinning tests:", spectra())
    print("Independent count tests:", count_entropy())
    print("First-hit mask tests:", obstruction())
