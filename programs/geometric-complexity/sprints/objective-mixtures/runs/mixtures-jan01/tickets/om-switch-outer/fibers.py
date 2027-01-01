"""A shared tie in a redundant lift, and a strictly positive flow per gate."""
from fractions import Fraction as F
from itertools import product


def outer(a, b, c, t):
    return (all(0 <= v <= 1 for v in (a, b, c)) and
            abs(b-c) <= t <= 2-a-abs(b+c-1))


def midpoint(x, y):
    return tuple((a+b)/2 for a, b in zip(x, y))


def redundant():
    lo, hi = F(1, 8), F(7, 8)
    ul, ur, lb, lt = [(F(1, 2), b, c, F(3, 4))
                      for b, c in [(lo, lo), (hi, hi), (lo, hi), (hi, lo)]]
    assert midpoint(ul, ur) == midpoint(lb, lt)
    assert all(outer(*w) for w in (ul, ur, lb, lt))
    for a, b, c, t in ul, ur:
        assert t == 2-a-abs(b+c-1)
    for a, b, c, t in lb, lt:
        assert t == abs(b-c)
    checks = 0
    for da, db, dc in product(range(4), repeat=3):
        for a, b, c, _ in ul, ur, lb, lt:
            A, B, C = a+F(da, 24), b+F(db, 24), c+F(dc, 24)
            assert outer(A, B, C, abs(B-C))
            checks += 1
    # Actual shift -e_3/24. No choice at the upper and lower pairs
    # can be consistent with a common image of their midpoint.
    for scale in (24, 10**40):
        u = F(1, scale)
        up = [2-(a+u)-abs(b+c-1) for a, b, c, _ in (ul, ur)]
        low = [abs(b-c) for _, b, c, _ in (lb, lt)]
        assert sum(up) < sum(low)
    print(checks, 'translated triples, incompatible midpoint bounds at two scales')


def tied_flows():
    # Common-winner r=2. Three of the 15 pair slots have support
    # m + max(0, 2m) + max(0, -w_3) + max(0, -w_2), m=max(0, -w_1).
    # Add one segment on the first two and the usual independent box
    # on the remaining slots. Only the displayed gates vary below.
    cases = tied = 0
    # Also include the two lower facets and their joint outer normal.
    for w1, w3 in sorted(set(product((0, 1), repeat=2)) |
                         set(product((0, -1), repeat=2))):
        for p, q, r in product((F(0), F(1, 2), F(1)), repeat=3):
            flow = (1+2*q, 1, 1)
            choices = (p, q, r)
            z = [(m*(1-t), m*t) for m, t in zip(flow, choices)]
            loss = (3*max(0, -w1) + max(0, -w3)
                    + w1*z[0][1] + w3*z[2][1])
            assert loss >= 0
            for (a, b), t in zip(z, choices):
                assert 1-t <= a <= 3*(1-t) and t <= b <= 3*t
            forced = ((not w1 or (w1 > 0 and not p) or (w1 < 0 and p == q == 1))
                      and (not w3 or r == int(w3 < 0)))
            assert (loss == 0) == forced
            cases += 1
            tied += forced
    print(cases, 'comparison fixtures,', tied, 'maximizers')


if __name__ == '__main__':
    redundant()
    tied_flows()
