"""Finite checks on surplus triples, rational thresholds and the open endpoint."""
from fractions import Fraction as F
from itertools import product


def room(cost, m, a):
    p = 3 * cost + m
    return p < 3 + 38*a or 10*p + 8*m <= 10*(3 + 38*a) + 7*a


def check():
    cases = [0, 0, 0]
    for a, s, t in product(range(1, 18), range(9), range(9)):
        if room(2*s + 2*t, min(s, t), a):
            cases[0] += 1
            assert s + t <= 6*a
        if room(3*s + t, t, a):
            cases[1] += 1
            assert 2*s + t <= 9*a
        if 4*s + t <= 3 + 13*a and room(3*s + t, min(s, t), a):
            cases[2] += 1
            assert 3*s + t <= 12*a
    print("Endpoint tests on 1377 positive surplus triples, passes by case:", cases)
    assert not room(3*2 + 7, 2, 1)
    assert 3*(3*2 + 7) + 2 == 3 + 38  # zero endpoint alone would allow it
    assert not room(3*1 + 8, 8, 1)
    assert 3*(3*1 + 8) + 8 == 3 + 38
    # Once a = 0 the heavy condition directly forces s = t = 0.
    assert room(1, 0, 0)


def constants():
    for i in range(1, 1000):
        z = F(i, 3000)
        n, u = 32 - 15*z, 15 - 7*z
        lam = u/n
        assert F(15, 32) < lam < F(38, 81)
        assert 15*lam - 7 == 1/n and 32*lam - 15 == z/n
        H = (1+u)*z
        assert n - H - z > 22 and n - u - z > 14
        assert 17*28 < 32*15
        if z <= F(1, 4):
            assert n - H - z > 24
            assert u + 25 + H + z - n < 14
        else:
            assert max((1+a*u)/(3*a+1) for a in (1, 2)) < 4
        if z <= F(3, 10):
            assert n - H - z > 23
        else:
            assert H - 4 < F(5, 9)
            assert u - z - F(5, 9) > 11
            assert n - u - z - F(5, 9) > 13
    assert 15*27 == 11*12 + 21*13 and 17*13 + 15*10 < 15*25
    print("Checked 999 rational samples. Strict threshold", F(38, 81))


if __name__ == "__main__":
    constants()
    check()
