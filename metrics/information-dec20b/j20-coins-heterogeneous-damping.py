"""Finite-difference tensor controls. No numerical bound is used in the proof."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb, factorial

getcontext().prec = 100
getcontext().Emin = -999999999


def nodes(m):
    return [(1 + F(i, 10*m*m), F(m+j, 2*m), (-1)**(i+j)*comb(m, i)*comb(m, j))
            for i in range(m+1) for j in range(m+1)]


def tensors():
    checks = 0
    for m in range(2, 21):
        table = nodes(m)
        assert len({x/v for x, v, _ in table}) == len(table)
        assert sum(max(c, 0) for _, _, c in table) == 2**(2*m-1)
        for coord in [0, 1]:
            for u in sorted({row[1-coord] for row in table}):
                fiber = [row for row in table if row[1-coord] == u]
                for power in range(m):
                    assert sum(row[2]*row[coord]**power for row in fiber) == 0
                    checks += 1
    return checks


def dec(x):
    return D(x.numerator)/D(x.denominator)


def transmission(r, g):
    # sin^2(sqrt(r*(g-r))/2) via the entire series.
    a = r*(g-r)
    return sum((-1)**(j+1)*a**j/(2*factorial(2*j)) for j in range(1, 28))


def laws():
    tests = 0
    for m in range(2, 8):
        for n in [10**6, 10**9]:
            repeat = n // 2**(2*m)
            count = repeat * 2**(2*m-1)
            entries = [(dec(x)/n, 1/dec(v), c*repeat) for x, v, c in nodes(m)]
            masses = [sum(max(k*sign, 0)*transmission(r, g) for r, g, k in entries)
                      for sign in [-1, 1]]
            fill = (1-max(masses))/(n-count-1)
            assert 0 < fill < D(3)/n and 0 < min(masses) <= max(masses) < D('.3')
            assert 0 < abs(masses[0]-masses[1]) < D(n)**(1-m)
            for t in [1, 2, 8, 40, n//1000, n//2, n]:
                values = []
                for r, g, c in entries:
                    slow = 1-(g-r)/(g-2*r)*(-r*t).exp()
                    fast = (r/(g-2*r))*(-(g-r)*t).exp()
                    q = (slow+fast)/2
                    assert D('.01')*t/n <= q <= min(D('.5'), D(2)*t/n)
                    values.append((c, q, slow/2))
                for j in range(1, m+1):
                    whole = sum(c*q**j for c, q, _ in values)
                    slow = sum(c*s**j for c, _, s in values)
                    assert max(abs(whole), abs(slow), abs(whole-slow)) < D(n)**(1-m)
                    tests += 1
    return tests


if __name__ == "__main__":
    print("exact fiber powers", tensors())
    print("numerical full and split powers", laws())
