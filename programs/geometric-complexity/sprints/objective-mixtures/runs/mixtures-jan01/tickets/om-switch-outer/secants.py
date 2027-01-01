"""Exact identities for the reflected prefix contacts in secants.md."""
from fractions import Fraction
from itertools import product


def words(m):
    return product((-1, 1), repeat=m)


def reflected(bits, places):
    points = [0] * (len(bits) + 1)
    for i in reversed(range(len(bits))):
        points[i] = bits[i] * (places[i] + points[i + 1])
    return points


def check(m, radix, eps):
    places = [radix**i for i in reversed(range(m))]
    tails = [sum(places[j:]) for j in range(m + 1)]
    cols = [(s, reflected(s, places)) for s in words(m)]
    if radix == 2:
        assert sorted(x[0] for s, x in cols) == list(range(1-2**m, 2**m, 2))
    full = prefix = excluded = 0
    for j in range(1 if radix > 2 else m, m + 1):
        t, v = tails[j], places[j-1]
        assert t*t < eps*v*v
        for b in words(j):
            c = reflected(b, places)
            completions = [x[0] for s, x in cols if s[:j] == b]
            assert (min(completions), max(completions)) == (c[0]-t, c[0]+t)
            for s, x in cols:
                slack = x[0]**2 - 2*c[0]*x[0] + c[0]**2 - t*t
                if s[:j] == b:
                    excluded += 1
                    assert slack <= 0
                    continue
                assert slack > 0
                h = w = delta = back = 0
                for i in range(j):
                    if s[i] == b[i]:
                        continue
                    a, u = 2*(places[i]+c[i+1]), 2*(places[i]+x[i+1])
                    assert min(a, u) >= 1
                    w += a*u
                    h += 1
                    # Reverse domination by the same orientation rectangles.
                    q = 4*tails[0]
                    assert max(a, u) <= q
                    back += (q-a)*u+q*(q-u)
                    # With a suffix, the scale is set by its final live bit.
                    l = places[i] if radix > 2 else 1
                    p = Fraction(v*v, l)
                    assert a >= p and u >= l
                    delta += (a-p)*u+p*(u-l)
                assert w == slack + (t*t-x[j]**2) and t >= abs(x[j])
                assert q*q*h == w+back
                margin = eps*v*v-t*t+x[j]**2
                assert margin > 0 and delta >= 0
                assert slack == v*v*(h-eps) + delta + margin
                full += int(j == m)
                prefix += int(j < m)
    return full, prefix, excluded


def fractional():
    # Both endpoints of the top edge are excluded by this triangle.
    from fractions import Fraction as F
    for x, y in [(0, 0), (1, 0), (F(1, 2), 1)]:
        assert 0 <= y <= 1 and y <= 2*x and y <= 2*(1-x)
        assert x+1-y >= F(1, 2) and 1-x+1-y >= F(1, 2)
    assert 1-y == 0  # last vertex lies on the forbidden edge


if __name__ == "__main__":
    fractional()
    for base, shift in [(2, Fraction(1, 3)), (6, Fraction(1, 10)),
                        (10**15, Fraction(1, 10**24))]:
        counts = [check(m, base, shift) for m in range(1, 7)]
        print("base", base, "complete, proper, forbidden", tuple(map(sum, zip(*counts))))
