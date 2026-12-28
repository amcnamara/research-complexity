"""Exact last-row product and reciprocal checks for the balanced prefixes."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def statistics(s, k):
    # s classes, k positions per color. Count all nullity-zero and
    # nullity-one subsets by the number t of active classes modulo x.
    d = s+2
    i, j = [0]*(d+1), [0]*(d+1)
    n = 2*k
    for t in range(s+1):
        ways = comb(s, t) * n**t
        i[t] += ways
        i[t+1] += ways * (2+F(t*k, 2))
        j[t+1] += ways * F(t*(k-1), 2)
        j[t+2] += ways * (1+t*(n-1+comb(k, 2)) + comb(t, 2)*F((n-1)**2-(k-1)**2, 4))
    assert all(int(v) == v for v in i+j)
    # Counts of extensions of an individual minimal dependence.
    def singles(classes, take):
        return 0 if take < 0 else comb(classes, take)*n**take
    coeffs = []
    for m in range(d+1):
        q = 2*(i[m]+(i[m-1] if m else 0))+j[m]
        a = singles(s, m-2)
        b = singles(s-1, m-3)
        c = singles(s-2, m-4)
        left = j[m]-a-2*s*k*k*b-comb(s, 2)*k**4*c
        if k == 1:
            assert left == 0
            h = 0
        else:
            h = F(left, 2*s*comb(k, 2))
            assert h >= 0 and h == int(h)
        coeffs.append((int(q), a, int(h), b, c))
    return coeffs


def signs(n):
    return [(n-2*j, comb(n, j)) for j in range(n+1)]


def distribution(s, k):
    # u = sum of centered squares divided by two, v = sum of mixed
    # products, z = sum of products of two distinct mixed products.
    counts = Counter({(0, 0, 0): 1})
    for _ in range(s):
        extended = Counter()
        for (u, v, z), mult in counts.items():
            for (x, nx), (y, ny) in product(signs(k), repeat=2):
                extended[u+(x*x+y*y-2*k)//2, v+x*y, z+v*x*y] += mult*nx*ny
        counts = extended
    hist = Counter()
    coeffs = statistics(s, k)
    for (u, v, z), mult in counts.items():
        for r, weight in signs(2):
            twice = tuple(q-a*(r*r-2)//2-h*u-b*r*v-c*z for q, a, h, b, c in coeffs)
            assert all(x > 0 and x % 2 == 0 for x in twice)
            hist[tuple(x//2 for x in twice)] += mult*weight
    assert hist.total() == 2**(2+2*s*k)
    return hist


def binary_rank(vs):
    basis = {}
    for x in vs:
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def direct(s, k):
    # Construct X explicitly, then add each possible y and count spanning
    # choices directly. This check uses no character or nullity formula.
    d = s+2
    rows = [1, 1]
    next_bit = 2
    for _ in range(s):
        pivot = len(rows)
        rows.append(0)
        for i in range(1, 2*k):
            rows[pivot] ^= next_bit
            if i >= k:
                rows[0] ^= next_bit
            rows.append(next_bit)
            next_bit *= 2
    dim = len(rows)+1-d
    assert next_bit == 1 << dim and binary_rank(rows) == dim
    hist = Counter()
    for y in range(1 << dim):
        full = rows+[y]
        hist[tuple(sum(binary_rank(samples) == dim for samples in combinations(full, len(full)-j))
                   for j in range(d+1))] += 1 << (s+1)
    assert hist == distribution(s, k)
    print('direct prefix', s, k, 'final rows', 1 << dim)


def check(s, k):
    coeffs = statistics(s, k)
    hist = distribution(s, k)
    n = hist.total()
    for j, (q, *_) in enumerate(coeffs):
        assert sum(2*vals[j]*w for vals, w in hist.items()) == n*q
    d = s+2
    q, p = coeffs[d][:2]
    t, a = coeffs[d-1][:2]
    delta = 2*(p*t-a*q)
    if k == 3:
        assert delta == 2*36**s*(6+4*s-F(s, 6)*(11+F(21, 4)*(s-1)))
    ratio = sum(F(vals[d]*t, vals[d-1]*q)*w for vals, w in hist.items()) / n
    prod_list = tuple(range(2, d+1)) + (d,)
    joint = sum(w*prod(2*vals[j] for j in prod_list) for vals, w in hist.items())
    bound = n*prod(coeffs[j][0] for j in prod_list)
    assert joint > bound
    print('s k', s, k, 'distinct lists', len(hist), 'cross', delta,
          'reciprocal excess floor in billionths', (ratio-1)*10**9//1,
          'normalized product floor in millionths', 10**6*joint//bound, flush=True)


if __name__ == '__main__':
    for args in ((2, 1), (3, 1), (2, 2)):
        direct(*args)
    for args in ((5, 2), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3)):
        check(*args)
