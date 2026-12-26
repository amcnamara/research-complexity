"""Exact arithmetic checks for the alternating hidden-bit receiving example."""
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, isqrt, prod


# a + b sqrt(2) represented by a pair of integers. Common denominators cancel.
def mul(x, y):
    a, b = x
    c, d = y
    return a*c+2*b*d, a*d+b*c


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def rt(w):
    return (0, 2**(w//2)) if w % 2 else (2**(w//2), 0)


def times_i(z):
    return (-z[1][0], -z[1][1]), z[0]


def scale(z, a):
    return mul(z[0], a), mul(z[1], a)


def plus(x, y):
    return add(x[0], y[0]), add(x[1], y[1])


def energy(x):
    return add(mul(x[0], x[0]), mul(x[1], x[1]))


def transport(h, r):
    t = h + h//2
    total = 0
    for x in product(range(2), repeat=h*r):
        z = ((1, 0), (0, 0))
        target = 1
        for j in range(r):
            w = sum((1+i%2)*x[h*j+i] for i in range(h))
            z = plus(scale(z, rt(t-w)), scale(times_i(z), rt(w)))
            target *= 2**w + 2**(t-w)
        assert energy(z) == (target, 0)
        total += target
    assert total == (2 * 3**((h+1)//2) * 5**(h//2))**r
    return 2**(h*r)


def minor_checks():
    # A real rank-two solution must assign one of 16 sign patterns up to gauge.
    min_bounds = []
    prec = 10**20
    labels = [2, 4, 2, 4]

    def both(a, b):
        return [(a*b, 1), (b, a), (1, a*b)]

    def bracket(m, sign):
        lo = isqrt(m * prec**2 // 450)
        return (lo, lo+1) if sign == 1 else (-lo-1, -lo)

    def interval_prod(a, b):
        corners = [x*y for x in a for y in b]
        return min(corners), max(corners)

    for i in range(1, 4):
        row = both(labels[0], labels[i])
        col = both(*(v for j, v in enumerate(labels) if j not in (0, i)))
        minimum = 1
        for sign in product((-1, 1), repeat=4):
            table = [[bracket(a*c+b*d, 1 if u*v == 0 else sign[2*(u-1)+v-1])
                      for v, (c, d) in enumerate(col)] for u, (a, b) in enumerate(row)]
            lo = hi = 0
            for perm in permutations(range(3)):
                parity = sum(x > y for j, x in enumerate(perm) for y in perm[j+1:])
                term = ((-1)**parity,) * 2
                for j, k in enumerate(perm):
                    term = interval_prod(term, table[j][k])
                lo += term[0]
                hi += term[1]
            lower = F(max(lo, -hi), prec**3)
            assert lower > F(7, 10000)
            minimum = min(minimum, lower)
        min_bounds.append(int(10**7 * minimum))
    print("48 signed minors, lower bounds in 1e-7 units", min_bounds)


def exponent(t):
    b = 2 if t % 2 == 0 else 3
    e = 1
    while 2*b*e <= t:
        e *= b
    return e


def diagonals():
    cases = 0
    for h in range(64, 1025):
        t = h + h//2
        e, m = exponent(t), h//32
        assert (t+e) % 2 == 0 and 4*m < e <= t//2
        rem = (t+e)//2 - 2*m
        assert 0 <= rem <= t - 4*m
        assert (h+2)//3 >= 2*m and (h+1)//2 > 4*m
        if e % 2 == 0:
            fresh = 2**e+1
        else:
            x = 2**(e//3)
            q = x*x-x+1
            assert q % 9 == 3 and (q//3) % 8 == 3
            fresh = q//3
        assert isqrt(fresh)**2 < fresh
        assert (2**e+1) % fresh == 0
        assert gcd(fresh, (2**e+1)//fresh) == 1
        for step in range(-m, m+1):
            if step:
                assert gcd(fresh, 2**(e+4*step)+1) == 1
                cases += 1
    print("961 block lengths and", cases, "off-diagonal offsets")


if __name__ == "__main__":
    words = sum(transport(h, r) for h, r in [(2, 5), (3, 4), (4, 3), (7, 1)])
    z = ((1, 0), (0, 0))
    # Two tags on branch one give a negative identity. At w=3 the paths cancel.
    assert energy(plus(scale(z, rt(3)), scale(times_i(times_i(z)), rt(3)))) == (0, 0)
    print(words, "exact transport words and a cancellation control")
    minor_checks()
    diagonals()
