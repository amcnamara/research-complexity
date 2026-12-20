"""Exact local inversions and matched trace-distance controls."""
from fractions import Fraction as F
from itertools import product
from math import prod


def convolve(rows):
    h = [F(1)]
    for a, b in rows:
        g = [F(0)]*(len(h)+1)
        for i, v in enumerate(h):
            g[i] += a*v
            g[i+1] += b*v
        h = g
    return h


def predicted(exponent):
    e = F(1, 2**exponent)
    # Each pair of qubits has common imaginary off-diagonal entry i*c
    # and lower diagonal probability a+d*b. Its Helstrom test reads that bit.
    settings = [(e, [(e, e, e/2), (F(2, 5), F(1, 5), F(1, 6)), (1-2*e, e, e/2)]),
                (e, [(F(1, 3), F(1, 2), F(1, 6))]*3),
                (1-2*e, [(F(1, 4), F(0), F(1, 8))]*3)]
    b4 = sum(p*prod(d**4 for _, d, _ in pairs) for p, pairs in settings)
    mean = sum(p*prod(d for _, d, _ in pairs) for p, pairs in settings)
    assert mean**4 <= b4
    for bits in product(range(2), repeat=3):
        second, estimate = F(0), [F(0)]*4
        for mass, pairs in settings:
            dist = prod(d for _, d, _ in pairs)
            if not dist:
                continue
            for a, d, c in pairs:
                assert c*d > 0  # nonzero commutator
                for u in (a, a+d):
                    assert u*(1-u) >= c*c
            for out in product(range(2), repeat=3):
                prob = mass
                rows = []
                for b, t, (a, d, _) in zip(bits, out, pairs):
                    u = a+b*d
                    prob *= u if t else (1-u)
                    z = (t-a)/d
                    rows.append((1-z, z))
                raw = convolve(rows)
                assert sum(map(abs, raw))*dist**2 <= 1
                v = [z*dist**4/b4 for z in raw]
                second += prob*sum(z*z for z in v)
                estimate = [old+prob*z for old, z in zip(estimate, v)]
        assert estimate == [int(j == sum(bits)) for j in range(4)]
        assert second*b4 <= 1
    print("inverse and moment", exponent, "ok")


def flip(n):
    a = F(1, n*n)
    for sign in (-1, 1):
        moment = F(0)
        for y in product(range(2), repeat=n):
            likelihood = 1 + sign*a*(-1)**sum(y)
            moment += likelihood**2 / 2**n
        assert moment == 1+a*a
    erasure = ((a, 0, 1-a), (0, a, 1-a))
    noisy = (((1+a)/2, (1-a)/2, 0), ((1-a)/2, (1+a)/2, 0))
    for channel in (erasure, noisy):
        assert sum(abs(u-v) for u, v in zip(*channel)) == 2*a
    print("matched full local distances", n, "likelihood second moment", moment)


if __name__ == "__main__":
    for exponent in (2, 11, 57, 257):
        predicted(exponent)
    for length in (2, 3, 6, 9):
        flip(length)
