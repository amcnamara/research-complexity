"""Exact zero-bit iid and type controls with a hidden ambiguous observation."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod, comb


def observations(x):
    unknown = [i for i, a in enumerate(x) if a == 2]
    mass = F(1, 2**len(unknown))
    for pattern in product((0, 1), repeat=len(unknown)):
        y = list(x)
        for i, a in zip(unknown, pattern):
            y[i] = a
        yield tuple(y), mass


def swap(w, j):
    z = list(w)
    z[0], z[j] = z[j], z[0]
    return tuple(z)


def guesses(x):
    k = x.index(2)
    success = F(0)
    for y, p in observations(x):
        for j in range(len(x)):
            moved = swap(y, j)
            result = swap((2,)+moved[1:], j)
            assert (result == x) == (j == k)
            if result == x:
                success += p/len(x)
    assert success == F(1, len(x))


def run(n):
    eps = F(1, 2**(n*n))
    priors = [(F(1, 4), F(1, 4), F(1, 2)), (F(1, 3),)*3,
              ((1-eps)/2, (1-eps)/2, eps), (0, F(1, 3), F(2, 3))]
    ml = defaultdict(F)
    iid = [defaultdict(F) for _ in priors]
    hidden = 0
    for x in product(range(3), repeat=n):
        c = tuple(x.count(i) for i in range(3))
        px = [prod(p[i] for i in x) for p in priors]
        fallback = F(0)
        for y, v in observations(x):
            ml[c, y] = max(ml[c, y], v)
            for prior, opt in zip(px, iid):
                opt[y] = max(opt[y], prior*v)
            # At each site choose the observed bit or symbol 2 fairly.
            assert all(xi == yi or xi == 2 for xi, yi in zip(x, y))
            fallback += v*F(1, 2**n)
        assert fallback == F(1, 2**n)
        if c[2] == 1:
            guesses(x)
            hidden += 1
    types = defaultdict(F)
    for (c, _), val in ml.items():
        types[c] += val
    for (a, b, k), value in types.items():
        assert value == F(sum(comb(n, j) for j in range(a, a+k+1)), 2**k)
    for (a, b, k), opt in zip(priors, iid):
        assert sum(opt.values()) == (max(a, k/2)+max(b, k/2))**n
    return len(types), hidden


if __name__ == "__main__":
    data = [run(n) for n in range(1, 8)]
    print("types and hidden permutation checks", [sum(col) for col in zip(*data)])
