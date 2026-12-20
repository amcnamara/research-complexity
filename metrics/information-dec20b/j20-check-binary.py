"""Rational controls for the derivative thresholds and one public clock round."""
from fractions import Fraction as F
from itertools import product


def threshold():
    # ln(2) = twice atanh(1/3), first 20 terms plus a geometric tail.
    u = F(1, 3)
    lower = 2 * sum(u**j / j for j in range(1, 40, 2))
    upper = lower + 2 * u**41 / (41 * (1-u*u))
    for scale, m, a, b in [(F(1, 2), u, 23, 25), (3, F(63, 65), 0, 12)]:
        lo, hi = scale*lower, scale*upper
        z = 1-m*m
        assert m > hi*z and lo > m
        def critical(x):
            return x*(x-m)*z / (2*m*(m-x*z))
        assert F(a, 100) < critical(lo) < critical(hi) < F(b, 100)
        print(m, float(critical(lo)), float(critical(hi)))


def laws():
    # Sparse sender words and arbitrarily skewed receiver proposals.
    for v in product((0, 1, 2, 2**80), repeat=3):
        if sum(v):
            yield tuple(F(x, sum(v)) for x in v)


def clocks():
    count = 0
    for p, q in product(laws(), repeat=2):
        if min(q) == 0:
            continue
        for y, mass in enumerate(p):
            if not mass:
                continue
            ratio = mass / q[y]
            rates = tuple(max(F(0), ratio*qi-pi) for pi, qi in zip(p, q))
            assert rates[y] == 0
            for bins in (1, 2, 3, 4):
                # Fix the winner's hash to zero. The other hashes are iid.
                error = F(0)
                for a, b in product(range(bins), repeat=2):
                    labels = [a, b]
                    labels.insert(y, 0)
                    extra = sum(t for t, h in zip(rates, labels) if not h)
                    error += extra / (1+extra)
                error /= bins**2
                assert 0 <= error <= ratio / bins
                count += 1
    print(count, "conditional mismatch bounds")


if __name__ == "__main__":
    threshold()
    clocks()
