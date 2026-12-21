"""Exact small cases of the deconvolution, contraction and normalization steps."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def overlap(n, bits):
    r = n-2*bits.bit_count()
    return (r**3-(3*n-2)*r)//6


def moments():
    count = 0
    for n in range(3, 11):
        triples = [sum(1 << i for i in sites) for sites in combinations(range(n), 3)]
        pairs = Counter(a ^ b for a, b in product(triples, repeat=2))
        for s, num in pairs.items():
            assert num == {0: len(triples), 2: 2*comb(n-2, 2), 4: 6*(n-4), 6: 20}[s.bit_count()]
            count += 1
        triplesum = sum(1 for a, b, c in product(triples, repeat=3)
                        if (a ^ b ^ c).bit_count() == 3)
        m4 = sum(overlap(n, y)**4 for y in range(1 << n))//(1 << n)
        assert triplesum == sum(num*num for num in pairs.values()) == m4
        # Test the degree-three projection with repeated indices.
        gs = [F((-1)**j*(1+j%9), 7) for j in range(len(triples))]
        repeated = sum(g**3-3*g for g in gs)
        repeated += 3*sum((g*g-1)*h for i, g in enumerate(gs)
                          for j, h in enumerate(gs) if i != j)
        assert repeated/6 == sum(gs)*sum(g*g-1 for g in gs)/2-sum(g**3 for g in gs)/3
    return count


def noise():
    count = 0
    for n in range(3, 10):
        # Replacement with probability 1/100 means a flip with probability 1/200.
        weights = [199**(n-y.bit_count()) for y in range(1 << n)]
        terms = [overlap(n, y) for y in range(1 << n)]
        d = comb(n, 3)
        for x in range(1 << n):
            assert sum(weights[y]*terms[x ^ y] for y in range(1 << n)) == (
                198**3 * 200**(n-3) * terms[x])
            assert sum(terms[y]*terms[x ^ y] for y in range(1 << n)) == (1 << n)*terms[x]
            count += 1
        assert sum(t*t for t in terms) == (1 << n)*d
    return count


def cap():
    count = 0
    for v, c, j, k, d in product(range(9), repeat=5):
        if d > k or k > j:
            continue
        assert abs(min(v, c)-d) <= abs(min(v, j)-d)+k*(c < k)+c*(v > j)
        count += 1
    beta = F(1, 16)
    assert 8*(93*beta**4/216+beta**6/36) < F(1, 1000)
    assert 93*beta**4/216+93*beta**8/72 < F(1, 10**5)
    assert 15*beta**6/36 < F(1, 10**5)
    return count


if __name__ == "__main__":
    print("nonempty Fourier bins including constant", moments())
    print("noise and convolution", noise())
    print("cap cases", cap())
