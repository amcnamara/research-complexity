"""Exact sign layer, half-sample, and late-cutoff checks."""

from fractions import Fraction
from math import comb


def layer(a, b, j):
    """j-th elementary symmetric sum of a plus signs and b minus signs."""
    return sum((-1)**z * comb(b, z) * comb(a, j-z)
               for z in range(max(0, j-a), min(j, b)+1))


def two_stage(a, b, j):
    t = a+b
    r = min(j, t-j)
    count = 0
    for u in range(max(0, 2*r-b), min(a, 2*r)+1):
        v = 2*r-u
        extra = 1 if j <= r else (-1)**(b-v)
        count += comb(a, u) * comb(b, v) * extra * layer(u, v, r)
    return Fraction(count, comb(t, 2*r)*comb(2*r, r))


def raw_layers():
    tested = 0
    for t in range(41):
        for a in range(t+1):
            b = t-a
            for j in range(t+1):
                actual = layer(a, b, j)
                assert abs(actual) <= 2**max(a, b)
                assert two_stage(a, b, j) == Fraction(actual, comb(t, j))
                if 2*j == t:
                    assert abs(actual)*2**min(a, b) <= (t+1)*comb(t, j)
                tested += 1
        for x in (Fraction(7, 8), Fraction(31, 32), Fraction(53823, 53824)):
            assert sum(comb(t, j)*x**(2*min(j, t-j)) for j in range(t+1)) <= 2*(1+x*x)**t
    print("deterministic sign layers", tested)


def coins():
    # Extremal independent biases. Count using the polynomial for the number of pluses.
    tested = 0
    for s in range(0, 31, 2):
        for biased in range(s+1):
            counts = [1]
            for i in range(s):
                p = 3 if i < biased else 1
                counts = [x*(4-p)+y*p for x, y in zip(counts+[0], [0]+counts)]
            assert sum(counts) == 4**s
            early = sum(c*Fraction(1, 2**min(a, s-a)) for a, c in enumerate(counts))
            assert early/4**s <= 2*Fraction(7, 8)**s
            actual = sum(c*abs(layer(a, s-a, s//2)) for a, c in enumerate(counts))
            assert actual <= early*(s+1)*comb(s, s//2)
            tested += 1
    print("independent endpoint laws", tested)


def late_cutoff():
    # t=0, a=d'=1 violates (t or not a or not d'). All other bits read as one.
    for q in range(1, 101):
        signed = sum(layer(2*q, 1, j) for j in range(q+1))
        assert signed == comb(2*q, q)
        assert signed*(2*q+1) >= 2**(2*q)
        if q in (1, 2, 4, 8):
            print("late cutoff", q, Fraction(signed, 2**(2*q+1)))
    # Actual enforcer clauses at all-one settings plus the above adverse assignment.
    for t in (0, 1):
        a = b = c = d = 1
        satisfied = (t or a or not b, a or b or not c, b or c or not d,
                     b or c or d, t or not a or not d, t or not a or d)
        assert list(map(int, satisfied)) == [1, 1, 1, 1, t, 1]


if __name__ == "__main__":
    raw_layers()
    coins()
    late_cutoff()
