"""Certify the interval in bounds.md by rational inequalities only."""
from fractions import Fraction as F
from math import factorial

DELTA = F(1, 16)
A = F(3, 2)
LOW = F("0.19789002")
HIGH = F("0.19789004")


def reduced_log(y):
    """Enclose log y for 1 <= y <= 2 with the positive atanh series."""
    assert 1 <= y <= 2
    t = (y - 1) / (y + 1)
    n = 24
    left = sum(2 * t**(2*i+1) / (2*i+1) for i in range(n))
    return left, left + 2 * t**(2*n+1) / ((2*n+1) * (1-t*t))


L2, U2 = reduced_log(F(2))


def log_bounds(value):
    assert value > 0
    power = 0
    while value < 1:
        power -= 1
        value *= 2
    while value > 2:
        power += 1
        value /= 2
    left, right = reduced_log(value)
    return left + min(power * L2, power * U2), right + max(power * L2, power * U2)


def exp_bounds(x):
    """Taylor's remainder gives signs for exp(-x) on the full positive axis."""
    assert x >= 0
    left = sum((-x)**i / factorial(i) for i in range(42))
    return left, left + x**42 / factorial(42)


def rate_bounds(z):
    assert 0 < z < 1
    l, u = log_bounds(z)
    v, w = log_bounds(1-z)
    return 1 + (z*l + (1-z)*v)/L2, 1 + (z*u + (1-z)*w)/U2


def witness():
    x, y = F("0.006926267"), F("0.454644150")
    p, q = F("0.205419357"), F("0.875873324")
    assert q*x + (1-q)*y < DELTA
    assert q*log_bounds(q/p)[1] + (1-q)*log_bounds((1-q)/(1-p))[1] < A*L2
    assert p*rate_bounds(x)[1] + (1-p)*rate_bounds(y)[1] < HIGH
    assert rate_bounds(DELTA)[0] > F("0.66270")
    print("strictly feasible two-label witness, rate < 0.19789004")


def supporting_bound():
    t = F("7.385632626432")
    lam = F("1.020856474330")
    brackets = [(F("0.00692626750"), F("0.00692626752")),
                (F("0.45464415028"), F("0.45464415032"))]
    root = F("0.35355339059327376")
    assert 8*root*root < 1 and A == F(3, 2)
    c_lower = root * exp_bounds(t*DELTA)[0]
    assert 0 < brackets[0][0] < brackets[0][1] < brackets[1][0] < brackets[1][1] < F(1, 2)
    for left, right in brackets:
        # g' times ln 2, bounded above at the left and below at the right.
        assert log_bounds(left/(1-left))[1] + U2*lam*t*exp_bounds(t*left)[1] < 0
        assert log_bounds(right/(1-right))[0] + L2*lam*t*exp_bounds(t*right)[0] > 0
        assert rate_bounds(right)[0] - lam*exp_bounds(t*left)[1] + lam*c_lower > LOW
    print("both minimum brackets and supporting bound verified, rate > 0.19789002")


if __name__ == "__main__":
    witness()
    supporting_bound()
