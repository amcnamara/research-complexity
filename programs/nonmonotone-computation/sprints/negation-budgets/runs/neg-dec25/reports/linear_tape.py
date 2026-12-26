"""Finite controls for the constant-depth comparison. Run with assertions on."""
from fractions import Fraction
from functools import cache
from math import comb


def band_tests(n):
    size = 1 << n
    checks = 0
    words = range(size)
    for f in range(1 << size):
        def value(x):
            return f >> x & 1
        if any(value(x) > value(x | 1 << i) for x in words for i in range(n)):
            continue
        for a in range(n+1):
            for b in range(a, n+1):
                @cache
                def state(S, x):
                    # S is a set of variables fixed to zero. Each ordering
                    # of the same set leads to one common circuit state.
                    y = x & ~S
                    h = b - S.bit_count()
                    if y.bit_count() < a:
                        return 0
                    if y.bit_count() > h:
                        return 1
                    negative = S
                    for i in range(n):
                        bit = 1 << i
                        if bit & S:
                            continue
                        pseudo = (int((y & ~bit).bit_count() >= a) if h == a
                                  else state(S | bit, x))
                        if pseudo:
                            negative |= bit
                        if value(y):
                            assert pseudo >= int(not (y & bit))
                        else:
                            assert pseudo <= int(not (y & bit))
                    # Positive expansion of a full signed truth table.
                    # The checked rail inequalities force the correct answer.
                    return int(any(value(w) and (w & y) == w and
                                   (negative | w) == size-1 for w in words))
                for x in words:
                    t = x.bit_count()
                    assert state(0, x) == int(t > b or (t >= a and value(x)))
                    checks += 1
                assert state.cache_info().currsize <= size * sum(
                    comb(n, j) for j in range(b-a+1))
                state.cache_clear()
    return checks


def terminals():
    # H_2(2^-r) <= (r+2) / 2^r. Exact rational comparisons only.
    depths = []
    for a in (Fraction(1), Fraction(3, 2), Fraction(7, 4), Fraction(19, 10)):
        for c in (Fraction(1, 5), Fraction(1, 100), Fraction(1, 10000)):
            r = 2
            while (a/2)**r * (r+2) > c/4:
                r += 1
            tax = sum(a**i for i in range(r))
            gap = c / (4 * tax)
            assert a**r * Fraction(r+2, 2**r) + gap * tax <= c/2
            depths.append(r)
    return len(depths), max(depths)


def extraction():
    cases = 0
    for W in range(2, 42):
        for b in range(1, W):
            p = Fraction(W+b, 2*W)
            dyadic = p.denominator & (p.denominator - 1) == 0
            for h in range(38):
                H = 1 << h
                k = -(-H * p.numerator // p.denominator)
                strict = W * (2*k - H) > b * H
                assert strict == (H % p.denominator != 0)
                if not dyadic:
                    assert strict
                cases += 1
    return cases


if __name__ == "__main__":
    print("four-bit band rows", band_tests(4))
    print("terminal parameters and maximum depth", terminals())
    print("rounding checks", extraction())
