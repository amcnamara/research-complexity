"""Controls for the specialized quadratic levels, trade directions and interpolation budget."""
from itertools import combinations
from math import comb, factorial
from random import Random

from tight import rank


def level(x, b):
    return sum((1 << j) * sum(x[8*j+2*a] * x[8*j+2*a+1] for a in range(4))
               for j in range(b))


def monomials(x):
    return [1, *x, *(a*b for a, b in combinations(x, 2))]


def fibers(n):
    # The modular ranks certify lower bounds. The displayed q-t gives the upper bound.
    b = n//8
    levels = range(2**b-1, 2**(b+1)-1)
    rows = {t: [] for t in levels}
    dim = 1+n+comb(n, 2)
    rng = Random(n)
    for mask in range(1 << n):
        x = [(mask >> j) & 1 for j in range(n)]
        t = level(x, b)
        if t in rows:
            rows[t].append(mask)
    for masks in rows.values():
        # Sample for efficiency. Reaching the rank target already certifies the full fiber.
        sample = rng.sample(masks, min(4*dim, len(masks)))
        assert rank([monomials([(mask >> j) & 1 for j in range(n)]) for mask in sample]) == dim-1
    return len(rows)


def layers(n):
    # Values at the three adjacent cardinalities determine the whole quadratic.
    rows = []
    for size in (3, 4, 5):
        for chosen in combinations(range(n), size):
            rows.append(monomials([int(i in chosen) for i in range(n)]))
    assert rank(rows) == 1+n+comb(n, 2)


def tight_span(r, size):
    k = 3*r
    pairs = list(combinations(range(k), 2))
    s = set(range(size))
    rows = []
    for a in combinations(range(k), r):
        if len(s.intersection(a)) in (1, 2):
            rows.append([int(j in a and l in a) for j, l in pairs])
    assert rank(rows) == len(pairs)-1


def allocation(r):
    k, d, l = 3*r, comb(3*r, 2), r//3
    high = k-l
    unit = 2**(r**3)
    M = high * unit
    rare = M >> (r*r)
    common = (r*M-l*rare)//high
    used = 2**(k+r*r)
    assert high*common + l*rare == r*M
    assert min(rare, common, M-rare, M-common) > used
    assert 3*common - M > used and 2*M-5*common-l*rare > used
    assert d*factorial(k)*2**l < 2**(r*r)
    assert M.bit_length()+1 < d**3//4
    assert 2**(l//8) <= 2**l


if __name__ == '__main__':
    print('Quadratic levels checked', sum(fibers(n) for n in (8, 9, 16, 17)))
    for n in range(7, 13):
        layers(n)
    print('Three-layer rank checks', 6)
    for r in (3, 4):
        for size in range(3, 6):
            tight_span(r, size)
    print('Clique facet ranks', 6)
    for r in range(24, 101):
        allocation(r)
    print('Mass and grid budget checks', 77)
