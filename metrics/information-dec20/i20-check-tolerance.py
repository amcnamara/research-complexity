"""Rational log enclosures and exhaustive checks for the subset menu."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def natural(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    partial = 2*sum(z**j/j for j in range(1, 34, 2))
    return partial, partial + 2*z**35/(35*(1-z*z))


def bits(x):
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    lo, hi = natural(x)
    a, b = natural(F(2))
    return (k + lo/b, k + hi/a)


def entropy(p):
    return tuple(-p*u-(1-p)*v for u, v in zip(bits(p)[::-1], bits(1-p)[::-1]))


def mark(d):
    return tuple(x-y/2 for x, y in zip(entropy((1+d)/2), entropy(d)[::-1]))


def bounds():
    assert entropy(F(1, 16384))[1] < F(1, 1000)
    assert mark(F(12, 1000))[1] < F(954, 1000)
    assert mark(F(202, 10000))[0] > F(9284, 10000)
    assert mark(F(64, 10000))[0] > F(972, 1000)
    for a, g in [(F(0), F(1, 6)), (F(0), F(1)), (F(5, 9), F(1))]:
        cross = -sum(x*bits(p)[0] for x, p in zip(
            (a, 1-a, g, 1-g), (F(1, 4), F(4, 7), F(3, 4), F(3, 7))))/2
        assert cross < F(948, 1000)
    a, g = F(1, 1000), F(1, 3)
    assert (2*51004 - 100000*a - 101800*(1-a))/(100000*g) < F(64, 10000)
    assert (g-a)*9284+(1-g+a)*9720 > 9574


def subset_test(n):
    l = n//2
    count = 0
    for membership in combinations(range(n), l):
        s = set(membership)
        for j in range(n+1):
            flags = [set(z) for z in combinations(range(n), j)]
            if j <= l:
                assert sum(z <= s for z in flags) == comb(l, j)
                for z in flags:
                    if z <= s:
                        t = F(1, 8192)
                        # Common sampled count followed by a uniform hit.
                        mass = comb(l, j)*t**j*(1-t)**(l-j)/comb(l, j)
                        assert mass == t**len(z)*(1-t)**len(s-z)
                        count += 1
            if j >= l:
                assert sum(z >= s for z in flags) == comb(n-l, j-l)
    return count


if __name__ == "__main__":
    bounds()
    print("all rate enclosures pass, flag masses", sum(map(subset_test, range(2, 10))))
