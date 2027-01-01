"""Projective image tests and exact pairing averages, in rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from collections import Counter


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def line(v):
    a = gcd(*v)
    if not a:
        return None
    if next(x for x in v if x) < 0:
        a = -a
    return tuple(x//a for x in v)


def cube():
    # Monomials are bit masks in decreasing weight. Each row has
    # its pivot and an optional tail of strictly smaller weight.
    k = 4
    u = [j for j in range(1 << k) if j.bit_count() <= 2]
    trials = 0
    for shift in (False, True):
        for mask in range(1 << len(u)):
            piv = [i for j, i in enumerate(u) if mask >> j & 1]
            def values(x):
                def val(i):
                    return int(i & x == i)
                return tuple(val(i) + shift*sum(((2*i+j)%5-2)*val(j)
                                                 for j in u if j < i)
                             for i in piv)
            lines = {line(values(x)) for x in range(1 << k)} - {None}
            t = len(lines)
            L = 1+t.bit_length()
            for i in range(k):
                deg = sum((p >> i) & 1 for p in piv)
                assert deg <= 2*L+1
            seen = 0
            matching = []
            for p in reversed(piv):
                if p and not (p & seen):
                    seen |= p
                    matching.append(p)
            m = len(matching)
            assert 2**m <= 1+m*t
            assert m <= 2*L and len(piv) <= 1+4*L*(2*L+1)
            trials += 1
    print('cube trials', trials)


def spectrum(k):
    m = k//2
    edges = list(combinations(range(k), 2))
    # Coordinates of one balanced subcube, with the last bit on for odd k.
    bits = list(product((0, 1), repeat=m))
    rows = []
    for x in bits:
        y = [b for a in x for b in (a, 1-a)] + [1]*(k % 2)
        rows.append([y[i]*y[j] for i, j in edges])
    # Distinct characters of the pair flips give orthogonal vectors.
    cols = []
    for size in (0, 1, 2):
        for A in combinations(range(m), size):
            v = [sum((-1)**sum(x[i] for i in A)*a for x, a in zip(bits, col))
                 for col in zip(*rows)]
            assert dot(v, v) and all(dot(v, w) == 0 for w in cols)
            cols.append(v)
    assert all(sum(F(dot(v, y)**2, dot(v, v)) for v in cols) == dot(y, y)
               for y in rows)
    # Averaging over permutations makes an entry depend only on
    # how many vertices the two index edges have in common.
    total, count = Counter(), Counter()
    for i, e in enumerate(edges):
        for j, f in enumerate(edges):
            s = len(set(e) & set(f))
            total[s] += sum(F(v[i]*v[j], dot(v, v)) for v in cols)
            count[s] += 1
    a, b, c = (total[i]/count[i] for i in (2, 1, 0))
    const = a + 2*(k-2)*b + (k-2)*(k-3)//2*c
    star = a + (k-4)*b - (k-3)*c
    cycle = a - 2*b + c
    assert min(const, star, cycle) >= F(1, 8)
    assert const + (k-1)*star + (len(edges)-k)*cycle == len(cols)
    print('pairing', k, const, star, cycle)


if __name__ == '__main__':
    cube()
    for k in range(4, 11):
        spectrum(k)
