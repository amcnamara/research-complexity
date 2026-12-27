"""Exact integer controls on the probability gate and length map."""
from math import gcd, isqrt
from operator import ge, gt


def offset(d, strict):
    return int(strict or isqrt(d)**2 != d)


def nearest(y, d=2):
    # Choose q or q+1 by comparing squares at the midpoint.
    a = d*y*y
    q = isqrt(a)
    return q + (4*a > (2*q+1)**2)


def length(y, c=4, d=2, strict=False):
    x = nearest(y, d)
    return 4*(x*x + c*x*y + d*y*y) - offset(d, strict)


def check(h, c, d, strict, bound):
    assert 2*h < c and c*c-4*d == 2*c*h
    sig = offset(d, strict)
    cmp = gt if strict else ge
    total = hits = 0
    prev = 0
    for y in range(1, bound+1):
        size = length(y, c, d, strict)
        assert size > prev
        prev = size
        goal = nearest(y, d)
        # Sweep the lower and upper sides of the nearest-integer interval.
        for x in range(1, isqrt(d*y*y)+4):
            assert (x == goal) == (x*(x-1) < d*y*y <= x*(x+1))
            if c == 4 and d == 2 and x <= 20:
                choices = range(x*y+1)
            else:
                choices = {0, x*y//2, x*y-1, x*y}
            for u in choices:
                b = 4*h*u
                for e in (0, 1, 2, 4*c, 10**7):
                    total += 1
                    n = 4*(x*x + d*y*y + c*u) - sig + e
                    accept = cmp(2*c*b*(n-b), h*n*n)
                    assert accept == (e == 0 and x == goal and u == x*y)
                    if accept:
                        assert n == size
                        hits += 1
    assert hits == bound
    return total


def adverse():
    # Pell neighbors have extremely small normalized errors. At every
    # such pair one surplus vertex leaves a fixed integer deficit of 16.
    x, y = 1, 1
    for _ in range(120):
        assert abs(x*x-2*y*y) == 1 and x == nearest(y)
        n = length(y)
        b = 4*x*y
        assert 8*b*(n-b) > n*n
        assert (n+1)**2 - 8*b*(n+1-b) == 16
        x, y = x+2*y, x+y
    # A weak test with a square radicand must not grant the extra unit.
    for y in range(1, 51):
        x = 3*y
        b = 4*8*x*y
        n = length(y, 18, 9, True)
        assert n+1 == length(y, 18, 9, False)
        assert 2*9*b*(n+1-b) == 4*(n+1)**2
    # The shifted population increments are one or two at quarter.
    s = [length(y) for y in range(1, 10001)]
    steps = [b-a for a, b in zip(s, s[1:])]
    assert all(step > 8*i for i, step in enumerate(steps, 1))
    assert {nearest(y+1)-nearest(y) for y in range(1, 10001)} == {1, 2}
    print("120 Pell pairs, 50 square exceptions, largest sampled image gap", max(steps))


if __name__ == "__main__":
    print("quarter checks", check(1, 4, 2, False, 30))
    tested = cases = 0
    for den in range(3, 16):
        for num in range(1, (den-1)//2+1):
            if gcd(num, den) != 1:
                continue
            for strict in (False, True):
                tested += 1
                cases += check(2*num, 2*den, den*(den-2*num), strict, 11)
    print("further comparison settings", tested, "checks", cases)
    adverse()
