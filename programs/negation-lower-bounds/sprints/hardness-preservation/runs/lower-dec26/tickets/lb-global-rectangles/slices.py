"""Exact checks for matched overlaps, transversal weights and the slice spectrum."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial


def eigen(n, k, t, j):
    # Finite differences on j distinguished indices, l already in the old set.
    return sum((-1)**(j-l)*comb(j, l)
               * F(comb(t, l), comb(k, l))
               * F(comb(k-t, j-l), comb(n-k, j-l))
               for l in range(j+1))


def spectrum():
    count = 0
    for n in range(2, 25):
        for k in range(1, n):
            m = min(k, n-k)
            d = [comb(n, j)-(comb(n, j-1) if j else 0) for j in range(m+1)]
            if n >= 8:
                assert min(d[1:]) == n-1
                assert all(16*e >= n*n for e in d[2:])
            mu = {t: F(comb(k, t)*comb(n-k, k-t), comb(n, k))
                  for t in range(k-m, k+1)}
            eig = {t: [eigen(n, k, t, j) for j in range(m+1)] for t in mu}
            for i, j in product(range(m+1), repeat=2):
                assert sum(mu[t]*eig[t][i]*eig[t][j] for t in mu) == F(i == j, d[i])
                count += 1
            if n == 2*k-1:
                p = {t: F(comb(k-1, t-1), 2**(k-1)) for t in mu}
                assert sum(p[t]**2/mu[t] for t in p) == F(comb(n, k)*(k+1), 2*4**(k-1))
    return count


def overlap():
    count = 0
    for n in range(2, 7):
        for k in range(1, n):
            sets = list(map(frozenset, combinations(range(n), k)))
            first = sets[0]
            perms = list(permutations(range(n)))
            fixing = [p for p in perms if frozenset(p[:k]) == first]
            for second, image in product(sets, repeat=2):
                t = len(second & first)
                observed = sum(frozenset(p[i] for i in second) == image for p in fixing)
                want = factorial(k)*factorial(n-k)//(comb(k, t)*comb(n-k, k-t))
                assert observed == (want if len(image & first) == t else 0)
                count += 1
    return count


if __name__ == "__main__":
    print("spectral entries:", spectrum())
    print("conditional image counts:", overlap())
