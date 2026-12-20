"""Rational corner and frequency checks with floating entropy comparisons."""

from fractions import Fraction as F
from itertools import combinations
from math import isclose, log, log2


def split(p):
    if 0 in p:
        x = tuple(F(t > 0) for t in p)
    else:
        for count in range(3):
            threshold = sum(sorted(p)[:4-count]) / (3-count)
            x = tuple(min(F(1), t / threshold) for t in p)
            if sum(x) == 3:
                break
    y = tuple(t / u if t else F(0) for t, u in zip(p, x))
    assert sum(x) <= 3 and max(x) <= 1 and min(x) >= 0
    assert sum(sorted(y)[1:]) <= 1 and min(y) >= 0
    assert tuple(a * b for a, b in zip(x, y)) == p
    return (-sum(t * log2(u) for t, u in zip(p, x) if t),
            -sum(t * log2(u) for t, u in zip(p, y) if t))


def edge_checks(n):
    values = {}
    for a in range(n + 1):
        for b in range(n - a + 1):
            for c in range(n - a - b + 1):
                key = (a, b, c, n-a-b-c)
                p = tuple(F(v, n) for v in key)
                h, dual = split(p)
                entropy = -sum(t * log2(t) for t in p if t)
                assert isclose(h + dual, entropy, abs_tol=1e-13)
                values[key] = (h, dual)
    edges = endpoints = 0
    for key, (h, dual) in values.items():
        for i, j in combinations(range(4), 2):
            a, b = key[i], key[j]
            for shift in {1, min(a, b)}:
                if not 0 < shift <= min(a, b):
                    continue
                left, right = list(key), list(key)
                left[i] += shift
                left[j] -= shift
                right[i] -= shift
                right[j] += shift
                v, w = values[tuple(left)], values[tuple(right)]
                gap = 2*h - v[0] - w[0]
                rest = 2*dual - v[1] - w[1]
                assert min(gap, rest) >= -1e-13
                assert gap + rest <= 2*shift**2*(a+b)/(a*b*n*log(2)) + 1e-13
                edges += 1
                endpoints += shift == min(a, b)
    return len(values), edges, endpoints


def packet(d):
    mass = weighted = F(0)
    for j in range(1-d, d):
        k = 4*d + 2*j
        assert d < k < 6*d and k % 2 == 0
        weight = 1 - F(abs(j), d)
        mass += weight
        weighted += weight / (8*k*(k*k-1))
    assert mass == d and weighted >= F(1, 1728*d*d)


if __name__ == "__main__":
    print("rows, edge shifts, endpoints", edge_checks(24))
    for d in range(1, 129):
        packet(d)
    print("exact lower packets", 128)
