"""Pure integer arithmetic for the parallel upper, decoder and layer tests."""

from itertools import product
from math import comb, prod
from fractions import Fraction


def dyadic(z, j, s, e):
    return ((1 << j) + s * z)**e


def decoder_check(limit):
    signs = list(product((-1, 1), repeat=2))
    cases = branches = 0
    for k in range(1, limit + 1):
        zs = range(-k, k + 1)
        J = range(k.bit_length())
        filled = {z: {s: prod(dyadic(z, j, s, 2) for j in J) for s in (-1, 1)}
                  for z in zs if z}
        for f, g in product(filled, repeat=2):
            correct = signs.index((1 if f > 0 else -1, 1 if g > 0 else -1))
            data = [filled[f][s] * filled[g][t] for s, t in signs]
            assert 81 * (sum(data) - data[correct]) <= 19 * data[correct]
            assert sum(data) <= 4 * prod((k + 2**j)**4 for j in J)
            cases += 1
            for table in product((-1, 1), repeat=4):
                assert sum(w*d for w, d in zip(data, table)) * table[correct] >= 1
                branches += 1
    return cases, branches


def list_check():
    for r in range(1, 501):
        e = 2
        while 3**e < 2*r:
            e += 2
        assert (3**e + 1)**r < 2 * 3**(e*r)
        for v in range(1, 512):
            j = v.bit_length()-1
            assert dyadic(v, j, -1, e) * 3**e <= dyadic(v, j, 1, e)


def phase_check(n):
    u, v = [], []
    re, im = 1, 0
    for j in range(n + 1):
        u.append(re + im)
        v.append(re - im)
        assert max(u[j]**2, v[j]**2) <= 2**(j+1)
        re, im = -re-im, re-im
    upper = []
    # (1+sqrt(2))**k = a + b sqrt(2)
    a, b = 1, 0
    for k in range(n + 1):
        values = []
        for c in (u, v):
            terms = [comb(k, i) * c[i] for i in range(k + 1)]
            z = sum(terms)
            cost = sum(map(abs, terms))
            assert abs(z) == 1 and (cost <= 2*b or (cost-2*b)**2 <= 2*a*a)
            d = 3*z - 1
            assert d not in (0, 1)
            values.append(d > 0)
            if k == 13:
                upper.append(6*cost+3)
        assert values[0] ^ values[1] == bool(k % 2)
        a, b = a+2*b, a+b
    return upper


def layers():
    pairs = [(9, -1), (-1, 9), (-5, -5)]
    assert all(not (p > 0 and q > 0) for p, q in pairs)
    assert [sum(t) for t in zip(*[(p, q, p*q) for p, q in pairs])] == [3, 3, 7]

    count = 0
    for n in range(3, 10):
        for t in range(1, n):
            for j in range(n + 1):
                # The mean of one arbitrary j-set indicator, including endpoints.
                U = (1 << j)-1
                for k in range(t + 1):
                    s = sum(x & U == U and x.bit_count() == k for x in range(1 << n))
                    exact = Fraction(s, comb(n, k))
                    assert exact == Fraction(comb(k, j), comb(n, j))
                    assert exact <= Fraction(t, n)**j
                    count += 1
    return count


if __name__ == "__main__":
    print("pairs and decoded cases", decoder_check(28))
    list_check()
    print("exponents through 500, magnitudes through 511")
    print("two separate face counts at 13 of 0..96", phase_check(96))
    print("layer means", layers())
