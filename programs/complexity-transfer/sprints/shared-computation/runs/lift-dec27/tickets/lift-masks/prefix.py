"""Exact finite controls for elimination of one designated prefix.

Enumerate row and column tail types, independently of the probability
inequalities. Masses are given up to a common normalizing factor per side.
"""
from collections import Counter
from itertools import combinations_with_replacement
from fractions import Fraction as F


# Bit set of available first bits on Alice's side. For Bob the low two
# bits indicate the mixed prefixes, the high two the constant prefixes.
RIGID0, RIGID1, BOTH = 1, 2, 3
M0, M1, C0, C1, ALL = 1, 2, 4, 8, 15


def possible(row, col):
    out = 0
    for x in (0, 1):
        if row >> x & 1:
            for i in range(4):
                if col >> i & 1:
                    t = (i & 1) if i >= 2 else x ^ i
                    out |= 1 << t
    return out


# For each requested output set and each nonempty selection of row types,
# the largest compatible column set is all types permitting those outputs.
options = {}
for required in (1, 2, 3):
    for choice in range(1, 8):
        rr = [i for i in range(1, 4) if choice >> (i-1) & 1]
        cc = [j for j in range(1, 16)
              if all(possible(i, j) & required == required for i in rr)]
        options[required, choice] = (rr, cc)


def stats(rows, cols):
    a = sum(i.bit_count()*n for i, n in rows.items())
    m = sum((i & 3).bit_count()*n for i, n in cols.items())
    c = sum((i >> 2).bit_count()*n for i, n in cols.items())
    best = [0, 0]
    for (bits, _), (rr, cc) in options.items():
        product = sum(rows.get(i, 0) for i in rr)*sum(cols.get(i, 0) for i in cc)
        e = int(bits != 3)
        best[e] = max(best[e], product)
    return a, m, c, *best


def test():
    # Parent mass is a*((P-p)*m+p*c)/(4P).
    # Effective child mass is max(free*R^2, fixed*S)/R^2, with s=S/R^2.
    params = [(p, 20, r, 8) for p in (1, 2) for r in range(1, 8)]
    params += [(1, 11, 1, 10), (1, 10, 1, 9), (1, 40, 1, 64)]
    total = 0
    for row in combinations_with_replacement(range(1, 4), 4):
        for col in combinations_with_replacement(range(1, 16), 3):
            a, m, c, free, fixed = stats(Counter(row), Counter(col))
            for p, P, r, R in params:
                S = R**2 - r**2
                d = max(P*S + p*r**2, P*R**2 - p*r*R)
                best = max(free*R**2, fixed*S)
                assert a*((P-p)*m+p*c)*S*R**2 <= 4*d*best
                total += 1
    print(f"{total} controls on 10200 pairs of tail populations")


def ratio(rows, cols, p, s):
    a, m, c, free, fixed = stats(rows, cols)
    return (a*((1-p)*m+p*c)/4) / max(free, fixed*s)


def lower():
    count = 0
    for R in (2, 4, 8, 16):
        for t in range(1, R):
            r = F(t, R)
            s = 1-r**2
            row1 = {BOTH: 1}
            col1 = {ALL: R**2-t**2, C0: t**2, C1: t**2}
            row2 = {BOTH: R-t, RIGID0: t, RIGID1: t}
            col2 = {ALL: R-t, M0: t, M1: t}
            for p in (F(1, 16), F(1, 2), r/(1+r)):
                d1 = ratio(row1, col1, p, s)
                d2 = ratio(row2, col2, p, s)
                assert d1 == 1-p+p/s
                assert d2 == (1-p*r)/s
                if p == r/(1+r):
                    assert d1 == d2
                count += 1
    print(f"Both necessary ratios exact in {count} parameter pairs")


def extra():
    # The four original choices alone cannot reach the improved bound
    # with this stronger charge. Give constants disjoint tail supports.
    p, r = F(1, 11), F(1, 10)
    s = 1-r**2
    rows = {BOTH: 29, RIGID0: 3, RIGID1: 3}
    cols = {M0 | M1: 2871, M0: 297, M1: 297, C0: 2900, C1: 2900}
    a, m, c, free, fixed = stats(rows, cols)
    parent = a*((1-p)*m+p*c)/4
    original = max(s*35*2900, s*32*3168, 29*3465, 35*2871)
    bound = 1-p+p/s
    assert original*bound < parent <= bound*max(free, s*fixed)
    print("Original ratio, bound, best ratio:", parent/original, bound,
          ratio(rows, cols, p, s))


if __name__ == "__main__":
    test()
    lower()
    extra()
