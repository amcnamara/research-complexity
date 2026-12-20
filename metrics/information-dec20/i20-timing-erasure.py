"""Exact scalar checks of the inverse erasure law. Standard library."""
from fractions import Fraction as F
from itertools import product


def response_checks():
    points = [F(i, 16) for i in range(-16, 17)]
    for a, b, c in product(points, repeat=3):
        v = (a, b, c)
        for x in v:
            assert 1 - abs(x) <= 1 - x*x <= 2*(1-abs(x))
            pos, neg, zero = max(x, 0), max(-x, 0), 1-abs(x)
            assert pos + neg + zero == 1 and pos - neg == x
        assert 1 - (a*b*c)**2 <= sum(1-x*x for x in v)
    print(len(points)**3, 'joint response triples')


def controls():
    # For diagonal scalar spectra in a GHZ strategy. The tagged example
    # has one eligible Alice question out of six and one branch out of two.
    assert F(1, 6)*F(1, 2) == F(1, 12)
    # For the binary path the middle player's unused setting has probability 1/2.
    # Vary the erased fraction inside each event and the probe strength.
    tests = 0
    for base in (F(1, 2), F(1, 12)):
        for i, j in product((0, 5, 15, 100), (2, 8, 30, 120)):
            r = base/2**i
            a = F(1, 2**j)
            t = a*a/(1+a*a)
            delta = r*a/(1+a*a)
            active = r*t
            assert r*r*t*(1-t) == delta**2
            assert delta**2 <= r*active <= 2*delta**2
            tests += 1
    print(tests, 'erasure and signal pairs')


def mixture():
    # Positive slack for the approximating ordinary strategy, even when
    # the no-message supremum cannot be attained.
    for a, b in product(range(1, 41), repeat=2):
        delta, d = F(1, 2**a), F(1, 2**b)
        lam = delta/(2*(d+delta))
        assert lam*d+(1-lam)*delta/2 <= delta
        assert lam > 0
    print('1600 approximate mixtures')


def bonus():
    # Artificial curves d = r^k. Only a test of the exponent conversion.
    for k, j in product(range(2, 7), range(1, 11)):
        r = F(1, 2**j)
        delta = r**k
        price = k*r**(k-1)
        assert price*r-delta == (k-1)*delta
        assert (delta**2/r)**k == delta**(2*k-1)
        assert price**k == (k**k)*delta**(k-1)
    print('50 power-law scalings, no realizability assumption')


if __name__ == '__main__':
    response_checks()
    controls()
    mixture()
    bonus()
