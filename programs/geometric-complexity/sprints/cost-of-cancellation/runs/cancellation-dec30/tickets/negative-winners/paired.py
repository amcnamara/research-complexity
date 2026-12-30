"""Integers for the complementary face indices, including tied faces."""

from fractions import Fraction
from math import comb

from check import cyclic


def harmonic_weight(k):
    return 2 * sum((Fraction(1, i) for i in range(1, k + 1)), Fraction()) / (k + 1)


def combined(s, d, k, weight):
    r = k - 1
    dual = s + r - d
    vertices, facets = cyclic(s, d), cyclic(s, dual)
    count = 0
    vandermonde = 0
    for i in range(k):
        j = r - i
        x = comb(d, i)
        y = comb(dual, j)
        count += min(vertices * x // (i + 1), facets * y // (j + 1))
        vandermonde += x * y
    assert vandermonde == comb(s + r, r)
    assert count**2 * weight.denominator <= vertices * facets * vandermonde * weight.numerator
    if d == k == s - 1:
        # The identity on a simplex attains the separate incidence estimates.
        assert count == 2**s - 2
    if k == 2:
        assert count >= 2 * min(vertices, facets)


def main():
    tests = indices = 0
    for k in range(1, 51):
        weight = harmonic_weight(k)
        assert weight == sum(Fraction(1, (i + 1)*(k - i)) for i in range(k))
        for s in range(k + 1, 52):
            for d in range(k, s):
                combined(s, d, k, weight)
                tests += 1
                indices += k
    print(f"{tests} dimension triples, {indices} paired face indices, 50 simplex checks")
    # Balance the hidden cube dimensions on triples of bits. Fill the
    # unused display directions with one ordinary box. Test all remainders.
    cube_tests = 0
    for n in [*range(15, 129), *(2**j + i for j in (12, 24, 40) for i in range(3))]:
        d = n*(n+1)//2
        g = n//3
        p = comb(g, 2)
        unused = d - 9*p
        assert 0 <= unused <= 4*n
        for a in (2*d, 2*d + 1, 2*d + 2*p - 1, d*d.bit_length(), d*d):
            M = a//2 - unused
            m, extra = divmod(M, p)
            assert m >= 9 and 2*(m*p + extra + unused) == a - a%2
            for f in (0, 1, 2, 3):
                lost = p - comb(g-f, 2)
                retained = M - m*lost - min(extra, lost)
                assert retained >= M - f*(g-1)*((M + p - 1)//p)
                assert 0 <= retained <= a//2
                cube_tests += 1
    print(f"{cube_tests} cube allocation and local loss checks")


if __name__ == "__main__":
    main()
