"""Check interpolation for scalar.md at three finite sizes.

Rank after reduction of rational entries gives a lower bound on real rank.
All entries before the rank test have only powers of two in the denominator.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb, prod

prime = 1009
delta = Q(1, 2**24)


def factors(w, k):
    assert 0 < w < delta
    out = [1+w]
    for p in (Q(1, 2), Q(-1, 2)):
        value = term = Q(1)
        for j in range(1, k):
            term *= w*(p-j+1)/j
            value += term
        out.append(value)
    assert min(out) > 0
    return out


def reduce_q(value):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def rank(rows, cols):
    basis = {}
    for row in rows:
        for i in range(cols):
            if not row[i]:
                continue
            if i in basis:
                row = [(a-row[i]*b) % prime for a, b in zip(row, basis[i])]
            else:
                c = pow(row[i], -1, prime)
                basis[i] = [c*b % prime for b in row]
                break
        if len(basis) == cols:
            break
    return len(basis)


def check(q):
    n, size = 6*q, 2**q
    k = n.bit_length()+1
    step = delta/(16*size)
    monomials = [indices for indices in product(range(size), repeat=3) if sum(indices) < size]
    groups = []
    for base in (delta/8, delta/4, delta/2):
        readings = []
        for bits in product(range(2), repeat=q):
            vals = [factors(base + 2**i*step*x, k) for i, x in enumerate(bits)]
            readings.append(tuple(reduce_q(prod(v)) for v in zip(*vals)))
        groups.append(readings)

    def evaluations():
        for three in product(*groups):
            z, a, b = (prod(v) % prime for v in zip(*three))
            yield [z**i * a**j * b**l % prime for i, j, l in monomials]

    r = rank(evaluations(), len(monomials))
    assert r == len(monomials) == comb(size+2, 3)
    print("n", n, "K", k, "degree below", size, "column rank", r)


if __name__ == "__main__":
    assert all(prime % j for j in range(2, 32))
    for value in (1, 2, 3):
        check(value)
