"""Rational interval proof of the field-mixture entropy calculation."""

from fractions import Fraction as F
from itertools import product


def log_bounds(x):
    assert x > 0
    if x < 1:
        low, high = log_bounds(1 / x)
        return -high, -low
    if x > 2:
        lo, hi = log_bounds(x / 2)
        a, b = log_bounds(F(2))
        return a + lo, b + hi
    z = (x - 1) / (x + 1)
    low = sum(2 * z**k / k for k in range(1, 20, 2))
    return low, low + 2 * z**21 / (21 * (1 - z**2))


def field_law(odds):
    row = [odds**k / (13 if k in (0, 3) else 1) for k in counts]
    return [x / sum(row) for x in row]


def entropy_lower(p):
    return sum(x * log_bounds(1 / x)[0] for x in p)


counts = [sum(x) for x in product([0, 1], repeat=3)]
p0, p1 = field_law(F(3, 11)), field_law(F(167))
p = [(11 * x + y) / 12 for x, y in zip(p0, p1)]
mean = sum(x * (-1)**(3 - k) for x, k in zip(p, counts))
conditional = (11 * entropy_lower(p0) + entropy_lower(p1)) / 12
advantage = (entropy_lower(p) + conditional) / 2 + F(61, 100) * mean
gap = advantage - log_bounds(F(8))[1]
assert mean > 0 and gap > 0
print(f"Certified positive gap, rounded display {float(gap):.8f}")
