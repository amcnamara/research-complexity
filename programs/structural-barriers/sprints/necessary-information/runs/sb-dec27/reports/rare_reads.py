"""Exact arithmetic and small shifted-strip checks for rare_reads.md."""

from fractions import Fraction as F
from itertools import product


def lottery(r, theta):
    t = F(r - 2, 3 * (r - 1))
    b = t - theta / r
    x = (F(1, 3) + theta / r) / (1 - b)
    c = theta / x
    a = b + c / r
    assert 0 < b <= t <= a < 1 and 0 < x < 1
    assert x * (1-a) == (1-x) * (1-b) * F(r-1, r) == F(1, 3)
    assert x * c == theta
    assert 1 + a - c/r == 1 + b == F(4*r-5, 3*(r-1)) - theta/r
    return a, c


def point(r):
    for j, mode, bad in product(range(r+1), range(3), range(2)):
        # 0 absent, 1 short, 2 long
        credit = [0, 1, 1-F(1, r)][mode]
        if j == r and mode == 1 and not bad:
            weight = 2
        elif mode and j >= 2 and (j < r or mode == 2):
            weight = 2-F(1, j)
        else:
            weight = int(j+mode > 0)
        assert j+(r-1)*credit <= 1+(r-1)*(weight+bad)
        yield 1


def masks(prime, m):
    # Work in the first two offset coordinates. The third is minus their sum.
    strip = {a % prime for a in range(-m, m+1)}
    last = None
    p = F(2*m+1, prime)
    for shift in range(3*m+2):
        third = {(x+shift) % prime for x in strip}
        levels = [0]*4
        for a, b in product(range(prime), repeat=2):
            levels[(a in strip) + (b in strip) + ((-a-b) % prime in third)] += 1
        c = levels[3]
        if last is None:
            assert c == 3*m*m + 3*m + 1
        else:
            assert abs(last-c) <= 2*m+1
        assert F(sum(levels[1:])-c, prime**2) == 3*p*(1-p)
        assert sum(i*k for i, k in enumerate(levels)) == 3*(2*m+1)*prime
        last = c
        yield 1
    # When 6*m+1 equals the modulus the last shift wraps and retains
    # the single corner a=b=m. This is outside the construction.
    assert 6*m+1 <= prime and last == int(6*m+1 == prime)
    if 6*m+1 == prime:
        assert (-2*m) % prime in third


def main():
    for r in range(3, 65):
        t = F(r-2, 3*(r-1))
        cap = (t/r)**r / (3*(1-t))
        for k in range(9):
            a, c = lottery(r, cap*k/8)
            assert c <= (a/r)**r
    print("General lotteries", 62*9)
    print("Point cases", sum(sum(point(r)) for r in range(3, 65)))
    for k in range(1001):
        a, c = lottery(3, F(k, 10**6))
        assert c <= F(1, 400)
        assert 3*F(58, 1000)*F(942, 1000) < a-c < 3*F(61, 1000)*F(939, 1000)
    assert 3*F(58, 1000)**2/4 > F(1, 400)
    print("Three-slope lotteries", 1001)
    print("Shifted masks", sum(sum(masks(p, m)) for p in (13, 17, 29, 43, 67, 97)
                               for m in range((p-1)//6 + 1)))
    assert F(7, 6)-F(1, 3000) == F(3499, 3000)
    assert 55199**3499 * 2**3000 > 100000**3499
    print("Third read allowance 1/1000, rate", 2**(-3000/3499))


if __name__ == "__main__":
    main()
