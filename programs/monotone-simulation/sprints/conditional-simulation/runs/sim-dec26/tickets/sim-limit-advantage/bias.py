"""Exhaustive exact score split on overlapping queries and variable stop times."""
from fractions import Fraction as F
from itertools import product


def transcript(x, mask, family):
    seen = 0

    def bit(j):
        nonlocal seen
        b = 1 << j
        if mask & b:
            seen |= b
        return bool(x & b)

    a = (bit(0) and bit(1)) or (bit(2) and bit(3))
    if a:
        c = (bit(0) or bit(4)) and (bit(1) or bit(3))
    else:
        c = (bit(4) and bit(2)) or bit(1)
    if family == 0:
        return 2*int(a)+int(c), seen
    if c:
        d = bit(1) or bit(4)
    else:
        d = bit(0) and bit(3)
    return 4*int(a)+2*int(c)+int(d), seen


def check():
    cases = leaves = 0
    n = 5
    for a, family, cuts in product((1, 2, 4, 5, 7), range(2),
                                    [(3, 0, 4, 1, 5, 3, 3, 6),
                                     (0, 1, 2, 3, 4, 5, 6, 5),
                                     (6, 6, 3, 2, 1, 0, 0, 2)]):
        p = F(a, 8)
        total = expected = 0
        for mask in range(1 << n):
            qscore = v = length = u = payoff = read = 0
            for x in range(1 << n):
                w = x.bit_count()
                prob = p**w*(1-p)**(n-w)
                t, seen = transcript(x, mask, family)
                assert t == transcript(x, 0, family)[0]
                free = mask & ~seen
                j = (x & free).bit_count()
                z = (x & seen).bit_count()-p*seen.bit_count()
                g = int(w >= cuts[t])
                h = int(w+1 == cuts[t])
                qscore += prob*z
                v += prob*z*z
                length += prob*seen.bit_count()
                read += prob*g*z
                u += prob*g*(j-p*free.bit_count())
                payoff += prob*(free.bit_count()-j)*h
                expected += F(1, 2)*prob*(w-p*n)*g
                cases += 1
            assert qscore == 0 and v == p*(1-p)*length
            assert u == p*payoff and read*read <= v
            total += read+u
            leaves += 1
        assert total == expected
    return cases, leaves


if __name__ == "__main__":
    print("word-mask cases and mask identities", *check())
