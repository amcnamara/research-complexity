"""Finite stress tests and numerical evaluations for tradeoff.md and result.md."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import exp, expm1, factorial, fsum, lcm, log, log1p, prod, sqrt

TOL = 2e-11


def average(values):
    return fsum(values) / len(values)


def omitted(w):
    return -expm1(-w)


def threshold():
    lo, hi = 1.0, 2.0
    for _ in range(60):
        w = (lo + hi) / 2
        if exp(w) > 1 + 2 * w:
            hi = w
        else:
            lo = w
    return (lo + hi) / 2


def moments(freq):
    """Test the moment inequalities at the actual average log loss."""
    rate = -average([log(f) for f in freq])
    if rate == 0:
        return
    delta = average([1 - f for f in freq])
    moment = average([(1 - f)**2 for f in freq])
    assert delta <= omitted(rate) + TOL
    z = moment / delta
    assert -log1p(-z) / z <= rate / delta + TOL
    w = max(threshold(), rate)
    assert moment <= rate / w * omitted(w)**2 + TOL


def supports(h, b):
    """Exact balanced word and labeled matching counts, modulo row permutation."""
    t = b * h
    power = lcm(*range(1, t + 1))
    alphabet = range(h)
    # Labeled permutations are kept even when their words coincide.
    copies = tuple(tuple(i // b for i in p) for p in permutations(range(t)))
    balanced = set(copies)
    assert len(copies) == factorial(b)**h * len(balanced)
    lists = [frozenset(i for i in alphabet if mask & (1 << i))
             for mask in range(1, 2**h)]
    tested = feasible = 0
    for rows in combinations_with_replacement(lists, t):
        tested += 1
        degree = [sum(i in row for row in rows) for i in alphabet]
        incidences = sum(len(a | c) for a in rows for c in rows)
        assert incidences == sum(2 * t * d - d**2 for d in degree)
        matches = sum(all(i in row for i, row in zip(p, rows)) for p in copies)
        words = sum(all(i in row for i, row in zip(p, rows)) for p in balanced)
        assert matches == words * factorial(b)**h
        if not matches:
            continue
        feasible += 1
        # No rounding when comparing the integer powers of the permanent bound.
        assert matches**power <= prod(factorial(d)**(b * (power // d)) for d in degree)
        adjusted = [exp(log(factorial(d)) / d - log(factorial(t)) / t)
                    for d in degree]
        assert all(f <= d / t + 2 * (1 + log(t)) / t for d, f in zip(degree, adjusted))
        moments(adjusted)
    print("supports", h, b, tested, "with matchings", feasible)
    return tested


def mixtures():
    # Profiles include both the constant and the shared-core equality cases.
    weights = [i / 16 for i in range(1, 17)]
    count = 0
    for f in combinations_with_replacement(weights, 5):
        moments(f)
        count += 1
    print("column profiles", count)


def box_check(h, b):
    """Check coverage averaging exactly, including words with repeated symbols."""
    t = b * h
    tested = 0
    for m in range(1, h + 1):
        # Use all residual lists of a given cardinality for the probability test.
        residuals = list(combinations(range(h), m))
        for size in range(1, m + 1):
            for word in combinations_with_replacement(range(h), t):
                freq = [word.count(i) for i in range(h)]
                probability = Fraction()
                for residual in residuals:
                    lists = list(combinations(residual, size))
                    choices = [sum(i in row for row in lists) for i in residual]
                    probability += prod(Fraction(n, len(lists))**freq[i]
                                        for i, n in zip(residual, choices))
                probability /= len(residuals)
                assert probability >= Fraction(size, m)**(b * m)
                tested += 1
    print("coverage profiles", h, b, tested)


def example():
    a = threshold()
    print(f"transition {a / log(2):.9f} supplier bits per row")
    for rate in (1, 2):
        r = rate * log(2)
        w = max(r, a)
        x = 1 - r / w * omitted(w)
        y = 1 - r / w * omitted(w)**2
        print(f"rate {rate}: one {exp(-r):.9f}, one at pair optimum {x:.9f}, "
              f"two {y:.9f}, two at single optimum {1 - omitted(r)**2:.9f}")
    # Sparse example. The logarithmic bound is also checked without logs:
    # for rho = 1/8 and t=2048, v=1 gives a count below k^t/2.
    t, k = 2048, 2
    rho = 4 * sqrt(k / t)
    assert rho == 1/8
    penalty = (-rho * log(rho) - (1 - rho) * log1p(-rho)
               + rho * log(4) + log(2) / t) / (1 - rho)
    assert k * exp(-penalty) > 1
    assert 2 * 8**t * (4 * k)**(t // 8) < k**t * 7**(7 * t // 8)
    print(f"sparse: before ceiling {k * exp(-penalty):.9f}")


if __name__ == "__main__":
    for hb in [(2, 2), (2, 3), (3, 1), (4, 1)]:
        supports(*hb)
    mixtures()
    for hb in [(3, 2), (4, 1), (5, 1)]:
        box_check(*hb)
    example()
