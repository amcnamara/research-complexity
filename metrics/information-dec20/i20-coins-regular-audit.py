"""Exact audit variances, smoothing shifts and type symmetrization."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from collections import Counter
from math import factorial, prod


def audits():
    n = 6
    tests = 0
    for a in range(1, n+1):
        samples = list(combinations(range(n), a))
        for differences in product((-1, 0, 1), repeat=n):
            total = sum(differences)
            count = sum(d*d for d in differences)
            sums = [sum(differences[i] for i in s) for s in samples]
            assert n*sum(sums) == a*len(samples)*total
            var = F(sum((n*v-a*total)**2 for v in sums), a*a*len(sums))
            assert var == F(n-a, a*(n-1))*(n*count-total**2)
            assert var <= F(n, a)*count
            tests += 1
    return tests


def distribution(p, m):
    return {(x, y, m-x-y): F(factorial(m), prod(factorial(v) for v in (x, y, m-x-y))) *
            prod(r**v for r, v in zip(p, (x, y, m-x-y)))
            for x in range(m+1) for y in range(m-x+1)}


def shifts():
    tests = 0
    for p in ((F(1, 2), F(1, 3), F(1, 6)), (F(1, 4), F(1, 4), F(1, 2))):
        for m in range(15):
            base, high = distribution(p, m), distribution(p, m+1)
            for i, j in permutations(range(3), 2):
                tv = 0
                for c, w in high.items():
                    def offset(k):
                        key = tuple(v-int(l == k) for l, v in enumerate(c))
                        u = base.get(key, F(0))
                        assert u == w*c[k]/((m+1)*p[k])
                        return u

                    tv += abs(offset(i)-offset(j))/2
                assert 4*tv**2 <= (1/p[i]+1/p[j])/(m+1)
                tests += 1
    return tests


def symmetrize():
    # Ordered positions of each input letter matter before permutation.
    # The output law after permutation is constant on each joint type.
    words = list(product(range(2), repeat=4))
    tests = 0
    for x in words:
        counts = Counter()
        for order in permutations(range(4)):
            y = [0]*4
            for i, j in enumerate(order):
                y[j] = x[order[(i+1) % 4]] ^ int(i == 0)
            counts[tuple(y)] += 1
        seen = {}
        for y in words:
            key = tuple(sum(b for a, b in zip(x, y) if a == k) for k in range(2))
            assert seen.setdefault(key, counts[y]) == counts[y]
            tests += 1
    return tests


if __name__ == "__main__":
    print("Audit experiments:", audits())
    print("Multinomial shifts:", shifts())
    print("Symmetrized rows and outputs:", symmetrize())
