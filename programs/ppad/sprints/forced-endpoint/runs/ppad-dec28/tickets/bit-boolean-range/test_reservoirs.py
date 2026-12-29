"""Exact checks for the two interpolation steps, without graph search."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, lcm, prod


def weights(size, sample, request):
    return Fraction(prod(sample-i for i in range(request)),
                    prod(size-i for i in range(request)))


def average_monomial(R, outside, sample, support):
    if not (support - R) <= outside:
        return 0
    return weights(len(R), sample, len(support & R))


def subsets(S, low=0, high=None):
    if high is None:
        high = len(S)
    for k in range(low, high + 1):
        yield from map(frozenset, combinations(sorted(S), k))


def check_division():
    # On the cube, (|B|-t) B_U = (|U|-t) B_U + sum_{i outside U} B_{U+i}.
    # Check every monomial quotient, including infeasible formal samples.
    count = 0
    for d in range(1, 6):
        R = frozenset(range(d))
        S = frozenset(range(d + 3))
        for U in subsets(S, high=d-1):
            for outside in subsets(S-R):
                for t in range(len(S)+1):
                    s = t-len(outside)
                    val = (len(U)-t)*average_monomial(R, outside, s, U)
                    val += sum(average_monomial(R, outside, s, U | {i})
                               for i in S-U)
                    assert val == 0
                    count += 1
    return count


def majority(values):
    # Expectation under formal, possibly signed, product weights.
    n = len(values)
    return sum(prod(x if b else 1-x for b, x in zip(bits, values))
               for bits in product((0, 1), repeat=n) if sum(bits) > n//2)


def check_selectors():
    # Two labels determine the output. Vary both the chosen labels and
    # the truth table, and include illegal formal completions.
    M = 10
    blocks = [frozenset((i, i+1)) for i in range(0, M, 2)]
    support = [(0, 1), (1, 7), (2, 8), (3, 4), (8, 9)]
    outside_range, count = 0, 0
    for t in range(2, M-1):
        for i, j in support:
            for B in [frozenset(), frozenset(range(M)),
                      frozenset(range(1, M, 2)), frozenset((i,)), frozenset((j,))]:
                for table in product((0, 1), repeat=4):
                    a, b, c, e = table
                    values = []
                    for R in blocks:
                        s = t-len(B-R)
                        u = average_monomial(R, B-R, s, {i})
                        v = average_monomial(R, B-R, s, {j})
                        uv = average_monomial(R, B-R, s, {i, j})
                        values.append(a+(b-a)*u+(c-a)*v+(e-b-c+a)*uv)
                    outside_range += int(any(x < 0 or x > 1 for x in values))
                    assert majority(values) == table[int(i in B)+2*int(j in B)]
                    count += 1
    assert outside_range
    return count, outside_range


def check_layers():
    for d in range(1, 257):
        N = 4*d+1
        p = 1 << d.bit_length()
        D = lcm(*range(1, d+1))
        assert d < p <= 2*d and D % p
        for k in [p-1, p+1]:
            assert min(k, N-k) >= d and max(k, N-k) > 2*d
    # The symmetric multilinear coefficient of a function of weight.
    # A uniform layer mean can be fractional even for a dictator.
    for size in range(2, 11):
        for k in range(1, size):
            assert weights(size, k, 1) == Fraction(comb(size-1, k-1), comb(size, k))
            assert 0 < weights(size, k, 1) < 1


if __name__ == "__main__":
    check_layers()
    print("power-of-two and layer bounds checked through degree 256")
    print("divided monomials:", check_division())
    print("selector tests, including out-of-range values:", check_selectors())
