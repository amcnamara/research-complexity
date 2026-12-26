"""Exact tests of the correction for small n, d and a user-specified block count.
No asymptotic threshold is inferred from these small cases.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, lcm, prod

from boundary import beta, numerator


def plus(*terms):
    out = defaultdict(int)
    for coeff, poly in terms:
        for k, v in poly.items():
            out[k] += coeff*v
    return {k: v for k, v in out.items() if v}


def times(one, *args):
    table = one
    for x in args:
        out = defaultdict(int)
        for powers, val in table.items():
            for exps, weight in x.items():
                out[tuple(i+j for i, j in zip(powers, exps))] += val*weight
        table = {k: v for k, v in out.items() if v}
    return table


def integral_coeff(d, k, a):
    return sum(d*(-1)**j*comb(d-1, j)*a**(j+k+1)/(j+k+1) for j in range(d))


def parts(n, d, p):
    """Work in ordinary row coordinates. Return the full, upper and lower sums."""
    K, b = 2*p-1, d-2*(2*p-1)
    assert b >= 0 and p and K <= n
    one = {(0,)*n: 1}
    letters = [{tuple(int(i == j) for i in range(n)): 1} for j in range(n)]
    v = plus(*((F(1, n), z) for z in letters))
    h = [plus((1, z), (-1, v)) for z in letters]
    M = plus(*((F(1, n), times(x, x)) for x in h))
    E = plus((1, times(v, v)), (-1, M))
    groups = [(comb(K, j), times(one, *([M]*j+[E]*(K-j)))) for j in range(K+1)]
    low, high = plus(*groups[:p]), plus(*groups[p:])
    assert plus((1, low), (1, high)) == times(one, *([v]*(2*K)))
    for k in range(n+1):
        G = plus(*((1, times(one, *x)) for x in combinations(h, n-k)))
        common = times(G, *([v]*(b+k)))
        yield (times(common, *([v]*(2*K))), times(common, high), times(common, low))


def check(n, d, p):
    m, K, N = n+d, 2*p-1, n+d-2
    r, a = F(n, m), F(d, m)
    C = comb(m, n)
    all_terms, correction, remainder = [], [], []
    for k, (full, high, low) in enumerate(parts(n, d, p)):
        assert full == plus((1, high), (1, low))
        weight = C*integral_coeff(d, k, a)
        all_terms.append((weight, full))
        if k < K:
            correction.append((weight, high))
        remainder.append((weight, low if k < K else full))
    total, change, residual = map(lambda t: plus(*t), (all_terms, correction, remainder))
    assert total == plus((1, change), (1, residual))

    def term(poly, c):
        return poly.get(c, 0)*F(prod(factorial(x) for x in c), factorial(m))

    def boundary(c, endpoint):
        return F(numerator(c, endpoint), factorial(sum(c))*(n*endpoint.denominator)**sum(c))

    def counts(word):
        return tuple(word.count(i) for i in range(n))

    by_vector = {}
    for w in combinations_with_replacement(range(n), m):
        c = counts(w)
        base, raw = boundary(c, F(1)), boundary(c, r)
        assert base-raw == term(total, c)
        by_vector[c] = base-term(change, c)
        assert by_vector[c]-raw == term(residual, c)

    den = lcm(*(val.denominator for val in by_vector.values()))
    table = {c: int(val*den) for c, val in by_vector.items()}
    assert any(change.values())
    # Check all held words, summing over all counts of the deleted rows.
    for held in combinations_with_replacement(range(n), n+1):
        got = sum(table[counts(held+rest)] for rest in product(range(n), repeat=d-1))
        assert F(got, den) == boundary(counts(held), F(1))
    assert sum(val*factorial(m)//prod(factorial(x) for x in c)
               for c, val in table.items()) == den

    allowed = [tuple(j for j in range(n) if mask >> j & 1) for mask in range(2**n)]

    @cache
    def column(masks, c):
        if not masks:
            return table[c]
        return sum(column(masks[1:], tuple(x+(i == j) for i, x in enumerate(c)))
                   for j in allowed[masks[0]])

    peak = boxes = 0
    for masks in combinations_with_replacement(range(2**n), N):
        got = column(masks, (2,)+(0,)*(n-1))
        if masks.count(2**n-1) >= d:
            assert got == 0
        peak = max(peak, abs(got))
        boxes += 1
    assert boxes == comb(2**n+N-1, N)
    print(f"n={n} d={d} p={p} boxes={boxes} peak={F(peak, den)} "
          f"peak/beta={float(F(peak,den)/beta(n,d)):.5f}")


if __name__ == "__main__":
    for case in ((2, 4, 1), (3, 6, 2), (3, 8, 2), (4, 6, 2)):
        check(*case)
