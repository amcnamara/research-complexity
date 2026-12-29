"""Exact rational arithmetic for the eighth-moment price in rigidity.md."""
from fractions import Fraction as F
from itertools import product


def constants():
    # ln 2 = 2 atanh(1/3). Use two terms and a geometric tail.
    low = 2 * (F(1, 3) + F(1, 3**3 * 3))
    high = low + 2 * F(1, 5*3**5) / (1-F(1, 9))
    assert F(69, 100) < low < high < F(7, 10)
    assert F(1122, 1000)**8 > F(5, 2)
    assert F(943, 1000)**8 > F(5, 8)
    assert F(109, 100)**8 < 2
    m = (F(1122, 1000) + F(943, 1000)) / 2
    assert m == F(413, 400)
    assert 16*(m-1)/F(69, 100) < F(4, 5)
    assert 16*(1-m/F(109, 100))/F(7, 10) > F(6, 5)


def channel():
    for denominator in range(2, 32):
        for num in range(denominator+1):
            w = F(num, denominator)
            active = 2 * min(w, 1-w)
            pure = max(0, 2*w-1)
            erased = 1 - active - pure
            assert 0 <= erased <= 1
            for a, b in product((0, 1), repeat=2):
                assert pure*a + active*F(a+b, 2) + erased*b == w*a + (1-w)*b


def allocations():
    count = 0
    for a in range(1, 81):
        for b in range(1, a+1):
            for c in range(1, b+1):
                active = (a, b) if 6*c < b else (a, b, c)
                omitted = a + b + c - sum(active)
                for term in active:
                    # Multiply the slack comparison by 30.
                    assert 6*min(term, sum(active)-term)-30*omitted >= b
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    constants()
    channel()
    print("Rational prices and mixtures passed. Deficit triples", allocations())
