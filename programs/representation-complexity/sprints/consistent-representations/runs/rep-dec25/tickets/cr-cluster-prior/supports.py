"""Rational post-marginal support truncation on a paired comb. No rounding."""

from fractions import Fraction as Q
from itertools import product
from math import prod

m, n = 5, 6
K = n.bit_length() + 1
delta = Q(1, 2**24)
subsets = range(1 << m)


def split(s):
    """Maximal connected runs on the internal path."""
    start = 0
    for i in range(m+1):
        if s >> i & 1:
            continue
        if i > start:
            yield (1 << i) - (1 << start)
        start = i+1


def mobius(vals):
    z = list(vals)
    for i in range(m):
        for s in subsets:
            if s >> i & 1:
                z[s] -= z[s ^ (1 << i)]
    return z


def combine(a, b):
    z = [Q(0)]*len(subsets)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if x and y:
                z[i | j] += x*y
    assert sum(z) == sum(a)*sum(b)
    return z


def single_layer(x):
    # Each internal edge in the actual model is a pair of independent fair bits.
    # J(l,r,x)*J(l',r',x) at each site makes Z_U the square of this average.
    sums = [Q(0)]*len(subsets)
    for hidden in product(range(2), repeat=m-1):
        left = (0,) + hidden
        right = hidden + (0,)
        j = []
        for i, (a, b) in enumerate(zip(left, right)):
            v = 1 + 2*a + 3*b + 4*a*b + 5*x[i] + 3*x[-1]*(i == m-1)
            j.append(1+v*delta/64)
        assert min(j) >= 1 and max(j)**2 <= 1+delta
        for s in subsets:
            sums[s] += prod(j[i] for i in range(m) if s >> i & 1)
    return [v/2**(m-1) for v in sums]


def truncate(vals, cut=True):
    a = mobius(vals)
    for s in subsets:
        assert a[s] == prod(a[u] for u in split(s))
        assert abs(a[s]) <= Q(1, 2**(18*s.bit_count()))
    return [v if not cut or all(u.bit_count() < K for u in split(s)) else Q(0)
            for s, v in enumerate(a)]


def main():
    counts = [0, 0]
    zeros = errors = words = 0
    for x in product(range(2), repeat=n):
        words += 1
        g = single_layer(x)
        z = truncate([r*r for r in g], False)
        a, b = truncate(g), truncate([1/r for r in g])
        assert sum(z) == g[-1]**2 and min(sum(a), sum(b)) > 0
        for i, weights in enumerate((combine(z, combine(b, b)), combine(a, b))):
            weights[0] -= 1
            assert abs(sum(weights)) < Q(1, 2**K)
            for s, value in enumerate(weights):
                if not value:
                    continue
                assert s and all(u.bit_count() >= K for u in split(s))
                assert 2**K*abs(value) <= Q(1, 2**(14*s.bit_count()))
                counts[i] += 1
        # Last leaf has sum zero at x[-1]=1. Use its fixed fallback there.
        unary = (1-x[-1])*4**(m-1)
        p, estimate = unary*sum(z), unary*sum(a)**2
        assert abs(estimate-p) <= 5*p/2**K
        zeros += p == 0
        errors += estimate != p
    assert all(counts) and zeros == errors == words//2
    print(words, "words,", zeros, "zeros,", errors, "nonzero errors")
    print("nonvanishing scaled terms across all words", *counts)


if __name__ == "__main__":
    main()
