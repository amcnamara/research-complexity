"""Enclose the two critical Gaussian TV costs by integer arithmetic."""
from fractions import Fraction as F
from math import factorial, prod


def atan_interval(k):
    s = sum((-1)**i * F(1, (2*i+1)*k**(2*i+1)) for i in range(10))
    return s, s+F(1, 21*k**21)


def constants():
    a, b = atan_interval(5)
    c, d = atan_interval(239)
    pi = 16*a-4*d, 16*b-4*c
    s = sum(F(1, factorial(i)) for i in range(17))
    exp1 = s, s+F(2, factorial(17))
    return pi, exp1


def test(M, low, high):
    pi, exp1 = constants()
    k = M//2
    if M % 2 == 0:
        g2 = [F(factorial(k)**2)]*2
    else:
        g2 = [p*F(prod(range(1, M+1, 2)), 2**(k+1))**2 for p in pi]
    lower, upper = [F(M, 2)**M/(exp1[i]**M*g2[i]) for i in (1, 0)]
    print(M, float(lower)**0.5, float(upper)**0.5)
    assert F(low, 10**8)**2 < lower < upper < F(high, 10**8)**2


if __name__ == "__main__":
    test(3182, 1000110, 1000130)
    test(3183, 999950, 999975)
    assert F(2, 10**16) < F(10, 10**8)**2
