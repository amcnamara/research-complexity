"""Exact qubit diagonal controls with a one-percent uniform replacement."""
from fractions import Fraction as F
from itertools import product


def word_prob(p, word):
    a, b = F(1, 2), F(1, 2)
    for y in word:
        a *= p if y else 1-p
        b *= 1-p if y else p
    return a+b


def discrepancy(p, size):
    probs = [word_prob(p, w) for w in product((0, 1), repeat=size)]
    assert sum(probs) == 1
    return sum(abs(v - F(1, 2**size)) for v in probs)/2


if __name__ == "__main__":
    a, b, c = 3, 4, 5
    previous = F(1)
    for _ in range(8):
        assert a*a+b*b == c*c and b == a+1
        t = F(b*b-a*a, 2*c*c)
        for scale in (1, F(99, 100)):
            p = F(1, 2) + scale*t
            assert (p*p+(1-p)**2)/2 - F(1, 4) == (scale*t)**2
            assert 0 < discrepancy(p, 8) <= 8*t
        current = discrepancy(F(1, 2) + F(99, 100)*t, 8)
        assert current < previous
        previous = current
        print("bias", t, "noisy TV", float(current))
        a, b, c = 2*a+b+2*c, a+2*b+2*c, 2*a+2*b+3*c
