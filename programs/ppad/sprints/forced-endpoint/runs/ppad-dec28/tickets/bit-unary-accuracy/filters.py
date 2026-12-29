"""Exact rational checks of the filters and both branches of the completion."""
from fractions import Fraction as Q
from math import comb, isqrt


def cheb(d, x):
    t, u = Q(1), x
    for _ in range(d):
        t, u = u, 2*x*u-t
    return t


def degree(l, m, a):
    return isqrt((36*l*l*m-1)//a)+1


def test(m, l):
    a = l
    factors = []
    while a <= m and l < m:
        d = degree(l, m, a)
        den = cheb(d, 1+Q(a, m))
        assert den > 100**l
        factors.append((a, d, den))
        a *= 2
    total = min(l, m) + sum(d for a, d, den in factors)
    assert total**2 <= 32**2*m*min(m, l)
    values = []
    for k in range(m+1):
        b = Q(int(k == 0)) if k <= l else Q((-1)**l*comb(k-1, l))
        for a, d, den in factors:
            x = cheb(d, 1+Q(a-k, m))/den
            assert abs(x) <= 1
            if k >= a:
                assert abs(x) <= 1/den
            b *= x
        assert abs(b - int(k == 0)) <= Q(1, 4**l)
        values.append(b)
    return values


def main():
    tested = 0
    for m in (1, 2, 3, 4, 7, 8, 9, 17, 32, 65, 129):
        for l in sorted({1, 2, 3, 5, m//2+1, m-1 or 1, m, m+1}):
            values = test(m, l)
            tested += len(values)
            if m > 17:
                continue
            for k, f in enumerate(values):
                for h, g in enumerate(values):
                    for i in (0, 1):
                        for j in (0, 1):
                            colour = i if k else (j if h else i ^ j)
                            out = i+f*(j-i)+f*g*((i ^ j)-j)
                            assert abs(out-colour) <= Q(4, 4**l)
    print("integer filter evaluations", tested, "and all colour cases through width 17")


if __name__ == "__main__":
    main()
