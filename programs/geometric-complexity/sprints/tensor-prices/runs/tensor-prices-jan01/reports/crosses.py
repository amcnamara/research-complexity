"""Small arithmetic controls for the two cross counts and positive admixtures."""
from fractions import Fraction
from itertools import product
from math import comb, prod


def extremizers(m):
    # Base H > 1. Use integer exponents to avoid materializing huge entries.
    size = 1 << m
    count = 0
    for b in range(size):
        threshold = (b & -b) or size
        for a in range(size):
            exponent = threshold - 1 - a
            if (a & b).bit_count() == 1:
                assert exponent <= -1
            if exponent >= 0:
                assert a & b == 0
                count += 1
    assert count * 2 == (m + 2) * size
    return count


def uniform_leakage(m):
    # m free labels, fill to m using m other labels, on 3m in total.
    g = lambda j: (j - 1) * (j - 2) // 2
    scale = Fraction(1, 4**m)
    admixture = scale / (m*m)
    checks = 0
    for k in range(m+1):
        background = sum(g(j)*comb(k, j)*comb(3*m-k, m-j)
                         for j in range(k+1)) / Fraction(comb(3*m, m))
        assert 0 < background <= m*m
        # Check both endpoints for the whole deficit interval.
        for deficit in (0, scale):
            for j in range(min(1,k)+1):
                value = g(j) + (admixture*background + deficit)/(1-admixture)
                assert value >= 1 if j == 0 else 0 < value <= 4*scale
                checks += 1
    return checks


def shift(b):
    # Recheck the signed expansion in tp-shift/blocks.md at two fixed shifts.
    checks = 0
    for a in product(range(1,4), repeat=b):
        for e in (Fraction(1,b), Fraction(1,b+1)):
            rhs = 0
            for s in range(1 << b):
                if s.bit_count() % 2:
                    continue
                j = s.bit_length()
                p = prod(x for i,x in enumerate(a) if not s >> i & 1)
                rhs += e**s.bit_count() * ((1-(b-j)*e)*p +
                    e*sum(p//a[i]*(a[i]-1) for i in range(j,b)))
            assert rhs == prod(x-e for x in a)
            checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("Matched masses", [extremizers(m) for m in range(11)])
    print("Admixture checks", sum(uniform_leakage(m) for m in range(3, 33)))
    print("Block checks", sum(shift(b) for b in range(1, 8)))
