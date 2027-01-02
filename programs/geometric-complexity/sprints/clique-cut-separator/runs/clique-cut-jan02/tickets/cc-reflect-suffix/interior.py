"""Small checks for the full-dimensional background and strict margins."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, lcm
from random import Random

from window import decode, multiplier, padding, pairs, reading


def verify_axis():
    tests = 0
    for R in (3, 4, 5):
        labels = range(3*R)
        a = (Q((R-1)*(R-2), 2*R*(2*R-1)), -Q(R-2, 2*R), Q(1))
        den = lcm(*(x.denominator for x in a))
        assert max(map(abs, a)) == 1
        sums = dict.fromkeys(pairs(labels), 0)
        for mask in combinations(labels, R):
            weight = int(den*a[int(0 in mask)+int(1 in mask)])
            for e in pairs(mask):
                sums[e] += weight
        for e, v in sums.items():
            assert v == (den*comb(3*R-2, R-2) if e == (0, 1) else 0)
            tests += 1
    return tests


def block(t):
    # The signed control with two blocks of sizes five and ten.
    u = 5-t
    weights = u*(u-1)/90, u*t/50, t*(t-1)/20
    den = lcm(*(x.denominator for x in weights))
    return {e: (5+int(den*weights[(e[0] < 5)+(e[1] < 5)]), 5)
            for e in pairs(range(15))}


def projected_form(R, z):
    # Integer reading of 20*(j-2)*(j-3) on the first five labels.
    mass = Q(sum(z.values()), comb(R, 2))
    first = set(range(5))
    h = Q(sum(v*((i in first)+(j in first)) for (i, j), v in z.items()), R-1)
    return 20*(2*sum(z[e] for e in pairs(first))-4*h+6*mass)


def test_shifts():
    r, R, q = 5, 15, 8
    d, D = comb(3*r, 2), comb(3*R, 2)
    b = (32*factorial(d)*D**2*R**2-1).bit_length()
    scale = 1 << (q+b)
    plus, minus = multiplier(r)
    A = plus-minus
    rng = Random(24)
    background = {e: ((2*D << q)+rng.randrange(1 << q), rng.randrange(1 << q))
                  for e in pairs(range(3*R))}
    shift = decode(background)
    assert min(shift.values()) > 0 and max(shift.values()) < scale
    zero = {e: (7, 7) for e in pairs(range(15))}
    negative = dict(zero)
    negative[0, 1] = (3, 4)
    tested = raised = 0
    for tag, src in [('zero', zero), ('negative', negative),
                     ('strict', block(Q(3, 2))), ('tie', block(Q(2))),
                     ('free', block(Q(5, 2)))]:
        top = padding(r, R, src)
        fields = {e: tuple(scale*x+y for x, y in zip(top[e], background[e])) for e in top}
        new = decode(fields)
        assert all(v % scale == shift[e] for e, v in new.items())
        assert all((a % scale, c % scale) == background[e] for e, (a, c) in fields.items())
        assert (min(new.values()) < 0) == (tag == 'negative')
        old = decode(src)
        if tag == 'free':
            assert projected_form(r, old) < 0 and projected_form(R, new) < 0
        cuts = []
        for i, j in product(range(6), range(11)):
            sub = set(range(i)) | set(range(5, 5+j))
            for a, c in product(range(2), repeat=2):
                s = sub | set(range(15, 16+a-c))
                old_loss = Q(reading(r, old, sub, a, c), r*(r-1))
                new_loss = Q(reading(R, new, s), R*(R-1))
                offset = Q(reading(R, shift, s), R*(R-1))
                assert 0 < offset < scale/4
                assert new_loss-offset == scale*A*old_loss
                assert (new_loss < 0) == (old_loss < 0)
                assert abs(new_loss) >= Q(1 << q, R*(R-1))
                if (a, c) == (0, 1):
                    cuts.append(old_loss)
                raised += int(old_loss == 0 and new_loss > 0)
                tested += 1
        if tag in ('strict', 'tie', 'free'):
            assert (min(cuts) > 0)-(min(cuts) < 0) == dict(strict=-1, tie=0, free=1)[tag]
    return tested, raised


if __name__ == "__main__":
    print("Axis readings", verify_axis())
    print("Lifted comparisons and recovered ties", test_shifts())
