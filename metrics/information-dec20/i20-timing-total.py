"""Exact finite and logarithm certificates for summed traffic."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log2


def check_constants():
    assert 5**588*7**672 < 2**1445*3**1140
    assert (F(5, 2))**3 <= 2**4
    assert F(3, 4)*F(24, 25) < F(9, 10)**2
    assert F(8, 7)**2 < F(4, 3)
    assert (F(2, 3)**2 * F(1, 3))**(-1) <= 8
    upper = 9/16+15/16*log2(3)
    lower = 235/96+155/64*log2(3)-49/64*log2(5)-7/8*log2(7)
    print("Numerical rates:", upper, lower, "gap", lower-upper)


def lengths():
    count = 0
    for n in range(1, 401):
        l = n*7//8
        for a in range(n+1):
            # Number of type strings times 2^(a) never exceeds 3^n.
            assert comb(n, a)*2**a <= 3**n
            # Enumerate extreme assignments of requests to types.
            for j in {max(0, l-(n-a)), min(a, l)}:
                # Eight times the mean payload. Payload lengths are 2 and 4 bits.
                amount = 2*(6*j+4*(a-j)) + 4*(l-j)
                assert amount == 8*a+4*l
                count += 1
    return count


def flags():
    # Product reveal flags on every request of seven of eight sites.
    # Unrequested payloads are not part of the answer.
    n = 8
    cases = 0
    for inactive in range(n):
        for short in product(range(2), repeat=n):
            rows = defaultdict(int)
            for z in product(range(2), repeat=n):
                weight = 1
                for i in range(n):
                    p = (4 if short[i] else 0) if i == inactive else (6 if short[i] else 1)
                    weight *= p if z[i] else 8-p
                rows[z[:inactive]+z[inactive+1:]] += weight
            types = short[:inactive]+short[inactive+1:]
            assert sum(rows.values()) == 8**n
            for bits, weight in rows.items():
                expected = 8
                for tag, bit in zip(types, bits):
                    p = 6 if tag else 1
                    expected *= p if bit else 8-p
                assert expected == weight
            cases += 1
    return cases


def predictors():
    # Every feasible coupling with denominator 800. Compare geometric
    # likelihoods on the requested branch to the nested extreme.
    x, y, z = F(3, 4), F(9, 10), F(24, 25)
    base = x**200 * y**500 * z**100
    for j in range(101):
        counts = [100+j, 700-2*j, j]
        assert sum(counts) == 800
        assert counts[1]+2*counts[2] == 700
        assert x**counts[0] * y**counts[1] * z**counts[2] >= base
    return 101


if __name__ == "__main__":
    check_constants()
    print("Splits, product masks, couplings:", lengths(), flags(), predictors())
