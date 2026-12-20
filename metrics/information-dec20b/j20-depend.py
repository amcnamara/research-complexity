"""Exact dyadic count comparisons, mixed differences and odd count controls."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import product


def top(f, origin, steps):
    def evaluate(bits):
        t = list(origin)
        for j, flag in zip(steps, bits):
            t[j] += flag
        return f(*t) * (-1)**(len(steps)-sum(bits))
    return sum(evaluate(bits) for bits in product((0, 1), repeat=len(steps)))


def envelope():
    comparisons = logits = 0
    for d in (4, 6):
        for n in range(d, 11):
            c = n//2
            counts = range(-c, n-c+1)
            mult = {t: comb(n, c+t) for t in counts}
            for level in (1, 3):
                # Denominators shared across all words for the fixed exponent.
                loss = {t: level*t**d for t in counts}
                power = max(loss.values())
                target = {t: 1 << (power-loss[t]) for t in counts}
                z = sum(mult[t]*target[t] for t in counts)
                assert z >= mult[0] << power
                for t in counts:
                    for move in (-1, 1):
                        if t+move in counts:
                            assert abs(loss[t+move]-loss[t]) <= level*d*(abs(t)+1)**(d-1)
                            logits += 1
                quad = sum(mult[t] << (power-level*t*t) for t in counts)
                assert (quad-z) << (4*level) <= 4*z
                for r in (2, 3, 4):
                    centers = range(1-r, r)
                    def exponents(t):
                        return [level*(j**d+r**d*(t-j)**2) for j in centers]+[
                            level*(r**d-r*r+t*t)]
                    hi = max(power, max(max(exponents(t)) for t in counts))
                    total = 0
                    for t in counts:
                        terms = exponents(t)
                        if abs(t) >= r:
                            assert terms[-1] <= loss[t]
                        else:
                            assert terms[t+r-1] == loss[t]
                        value = sum(1 << (hi-e) for e in terms)
                        assert value >= target[t] << (hi-power)
                        total += mult[t]*value
                        comparisons += 1
                    zz = z << (hi-power)
                    assert (total-zz) << (level*(r**d-r*r)) <= 9*zz
    print(f"{comparisons} slice envelope tests and {logits} logit bounds")


def contrast():
    patterns = 0
    for d in (4, 6, 8):
        for t in range(-15, 16):
            diff = top(lambda x: -(x**d), [t], [0]*d)
            assert diff == -factorial(d)
            patterns += 1
    print(f"{patterns} even contrasts")


def odd_controls():
    count = 0
    for d in (3, 5, 7):
        for n in (12, 24, 36):
            for j in range(d+1):
                # On two populations of size n each, centered counts |a|,|b| ≤ n/2.
                def score(a, b, j=j, n=n, d=d):
                    return -(a**(d-1)+b**(d-1))*n + a**j*b**(d-j)
                for a, b in product(range(-n//2, n//2+1), repeat=2):
                    assert 2*score(a, b) <= -n*(a**(d-1)+b**(d-1))
                for t in ((0, 0), (-n//2, -n//2), (-1, 1)):
                    assert top(score, t, [0]*j+[1]*(d-j)) == factorial(j)*factorial(d-j)
                    count += 1
                assert F(top(score, (0, 0), [0]*j+[1]*(d-j)), n) > 0
    print(f"{count} odd mixed differences at the inverse-size scale")


if __name__ == "__main__":
    envelope()
    contrast()
    odd_controls()
