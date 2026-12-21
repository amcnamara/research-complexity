"""Exact checks. For masses a_i/N store exp(N * cost in nats) as a Fraction."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import prod

pairs = list(combinations(range(4), 2))


def optimum(a):
    # Direct water filling of unsaturated coordinates.
    if min(a) == 0:
        return F(1)
    b = sorted(a)
    slots = 3
    while b[-1] * slots > sum(b):
        b.pop()
        slots -= 1
    return prod(F(sum(b), slots*x)**x for x in b)


def decomposition(a):
    n = sum(a)
    base = prod(F(n, 3*x)**x for x in a if x)
    def gain(x):
        return F(3*x, n)**x * F(3*(n-x), 2*n)**(n-x) if 3*x > n else F(1)
    out = base * prod(map(gain, a))
    for i, j in pairs:
        x, y = sorted((a[i], a[j]), reverse=True)
        z = n - x - y
        if y >= z and y:
            out *= F(2*y, y+z)**y * F(2*z, y+z)**z / gain(y)
    return out


def check():
    n = 30
    rows = 0
    for i, j, k in combinations(range(n+3), 3):
        a = (i, j-i-1, k-j-1, n+2-k)
        assert optimum(a) == decomposition(a), a
        rows += 1
    checks = 0
    for perm in permutations(range(4)):
        lists = [[], []]
        for bits in product((0, 1), repeat=5):
            a = [84, 60, 28, 28]
            for bit, (i, j) in zip(bits, [(1,0), (0,2), (0,3), (1,2), (1,3)]):
                a[i] -= 5*bit
                a[j] += 5*bit
            assert (a[0]+2*a[1] > 200) == (sum(bits)==0)
            assert min(a) > 0 and optimum(a) == decomposition(a)
            lists[sum(bits)%2].append(tuple(a[i] for i in perm))
        for i, j in pairs:
            c, d = [Counter((v[i], v[j]) for v in block) for block in lists]
            assert (c != d) == ({perm[i], perm[j]} == {0, 1})
            checks += 1
        u, v = [prod(map(optimum, block)) for block in lists]
        assert u/v == F(60,58)**60 * F(56,58)**56 > 1
    print(rows, "grid rows,", checks, "projection comparisons, all permutations")


if __name__ == "__main__":
    check()
