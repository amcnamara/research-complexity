"""Exact profile and layer checks. Address x = (s,t,y) in binary order."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def column(a, fn):
    return sum(int(fn(x)) << x for x in range(1 << a))


def base(a):
    return tuple(column(a, lambda x: (x >> j) & 1) for j in reversed(range(a))) + (0,)


def common(a, i):
    k = a // 2
    return column(a, lambda x:
                  ((x & ((1 << k)-1)).bit_count() ^ (x >> i[x >> (k+1)]) ^ (x >> k)) & 1)


def full(a, i):
    # At a=7 there are 8 tags s. The all-zero tag prevents complements.
    k = a // 2
    f = common(a, i)
    return base(a) + tuple(f ^ column(a, lambda x: ((2*j) >> (x >> (k+1))) & 1)
                           for j in range(a*a))


def split(i):
    # Three overlapping restrictions of one varying column. Complete the
    # 36 data slots by functions of the high three address bits alone.
    masks = [column(6, lambda x: x >> 4 in (j, j+1)) for j in range(3)]
    f = common(6, i)
    out = list(base(6)) + [f & mask for mask in masks]
    for value in range(2, 256, 2):
        col = column(6, lambda x: (value >> (x >> 3)) & 1)
        if col not in out:
            out.append(col)
        if len(out) == 43:
            return tuple(out)
    raise AssertionError


def key(cols, a):
    # All-one counts determine all named patterns, including complements.
    # Compute the corresponding doubled counts directly by bit intersections.
    m, c = 1 << a, a+1+a*a
    mask = (1 << m)-1
    assert len(cols) == c and cols[:a+1] == base(a)
    assert len({min(v, v ^ mask) for v in cols}) == c
    doubled = [v | ((v ^ mask) << m) for v in cols]
    out = []
    for r in range(1+a//2):
        for js in combinations(range(c), r):
            x, y = mask, (1 << (2*m))-1
            for j in js:
                x &= cols[j]
                y &= doubled[j]
            out.append((x.bit_count(), y.bit_count()))
    return tuple(out)


def profiles():
    six = [split(i) for i in product(range(3), repeat=4)]
    seven = [full(7, tuple((x*z+v) % 3 for x in range(8)))
             for z in range(3) for v in range(3)]
    seven.extend(full(7, tuple(int(x == j) for x in range(8))) for j in range(8))
    for a, tables in ((6, six), (7, seven)):
        first = key(tables[0], a)
        assert len(set(tables)) == len(tables)
        assert all(key(t, a) == first for t in tables[1:])
        print("a, width, tables, inclusion counts per version", a, a*a, len(tables), len(first))

    # Remove the mixed-column checks. A fixed first column and either
    # second column still agree separately on tests against any two digits.
    left, right = six[0], six[-1]
    assert left[8] != right[8]
    for j in range(3):
        for mask in combinations(left[:6], j):
            u, v = left[8], right[8]
            for x in mask:
                u &= x
                v &= x
            assert u.bit_count() == v.bit_count()
    counts = [(left[7] & b).bit_count() for b in (left[8], right[8])]
    assert counts[0] != counts[1]
    print("mixed all-one counts if the first column is held fixed", counts)


def layers(a):
    # Normalized Krawtchouk coefficients, with exact integer recurrence.
    b = 2
    while b**6 < a:
        b += 2
    sizes = range(a//2-1-b, a//2-1)
    total = [0]*(a+1)
    for s in sizes:
        coeff = [1, a-2*s]
        for j in range(1, a):
            num = (a-2*s)*coeff[j] - (a-j+1)*coeff[j-1]
            assert num % (j+1) == 0
            coeff.append(num//(j+1))
        u = [Fraction(c, comb(a, j)) for j, c in enumerate(coeff)]
        assert all(u[a-j] == (-1)**s*u[j] for j in range(a+1))
        assert sum(c*v for c, v in zip(coeff, u)) == Fraction(2**a, comb(a, s))
        total = [x+y for x, y in zip(total, u)]
    assert total[0] == b and total[-1] == 0
    off = max(map(abs, total[1:])) / b
    factor = max(Fraction(2**a, b*comb(a, s)) for s in sizes)
    # Numerical constants here are finite controls only.
    assert off**6 * a**5 < 16**6
    assert factor**3 < 256**3 * a
    return b, float(off)*a**(5/6), float(factor)/a**(1/3)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    profiles()
    for a in (8, 9, 16, 17, 32, 33, 64, 65, 128, 129, 256, 257, 1024, 1025):
        print("a, band, scaled maximum off diagonal and norm", a, *layers(a))
