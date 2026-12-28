"""Finite tests for the threshold family. No CLOCK answers are computed."""

from collections import Counter
from itertools import product
from fractions import Fraction
from math import isqrt


def remainder(x, y):
    while x.bit_length() >= y.bit_length():
        x ^= y << (x.bit_length() - y.bit_length())
    return x


def field(s):
    return next(f for f in range(1 << s, 2 << s)
                if all(remainder(f, g) for g in range(2, 2 << (s // 2))))


def mul(x, y, f):
    ans = 0
    while y:
        if y & 1:
            ans ^= x
        x <<= 1
        y >>= 1
    return remainder(ans, f)


def shifts(m, s):
    f = field(s)
    size = 1 << s
    ans = []
    for x in range(size):
        powers = [1]
        for _ in range(m-1):
            powers.append(mul(x, powers[-1], f))
        ans.append([sum((((b & y).bit_count() & 1) << j)
                        for j, b in enumerate(powers)) for y in range(size)])
    return ans


def bias():
    checks = 0
    for m in range(2, 10):
        for j in (2, 3, 4):
            s = j + (m-1).bit_length()
            hist = Counter(x for row in shifts(m, s) for x in row)
            for mask in range(1, 1 << m):
                signed = sum(c*(-1)**((mask & x).bit_count())
                             for x, c in hist.items())
                assert abs(signed) <= (m-1) * (1 << s)
                checks += 1
    return checks


def rows(m, j):
    d = 1 << j
    s = j + (m-1).bit_length()
    z = range(1 << s)
    f = field(s)
    inc = shifts(m, s)
    lines = [tuple(u ^ mul(v, i, f) for i in range(d))
             for u, v in product(z, repeat=2)]
    for i in range(d):
        for t in range(i):
            assert len({(a[i], a[t]) for a in lines}) == len(lines)
    offsets = Counter()
    for a in lines:
        for b in lines:
            offsets[tuple(sorted(inc[u][v] for u, v in zip(a, b)))] += 1
    sets = Counter()
    for key, count in offsets.items():
        for x in range(1 << m):
            sets[tuple(sorted(v ^ x for v in key))] += count
    assert sum(sets.values()) == 1 << (m+4*s)
    return sets


def separation():
    m, d = 4, 4
    n = 1 << m
    sets = rows(m, 2)
    total = sum(sets.values())
    repeats = sum(c for t, c in sets.items() if len(set(t)) < d)
    assert 0 < repeats < total
    # Translate the unique switched bit to zero. Count all label backgrounds
    # that depend on the first 3 bits, and also some with a single changed bit.
    backgrounds = {sum(((a >> (i % 8)) & 1) << i for i in range(1, n))
                   for a in range(256)}
    backgrounds.update([2**i for i in range(1, n)])
    least = total
    for a in sorted(backgrounds):
        single = moment = tail = mean = second = 0
        hits = [0]*d
        for t, c in sets.items():
            j = t.count(0)
            x = sum((a >> i) & 1 for i in t)
            single += c*(j == 1)
            moment += c*j*(j-1)
            tail += c*((n*x - d*a.bit_count())**2 > 16*d*n*n)
            mean += c*x
            second += c*x*x
            for k in range(x, x+j):
                hits[k] += c
        assert mean*n == d*a.bit_count()*total
        assert (second*total - mean*mean)*2 <= d*total*total
        assert moment*8 <= total and single >= total//16
        assert 32*tail <= total and sum(hits)*n == d*total
        least = min(least, max(hits))
    assert least*320*isqrt(d) >= total
    # Swap two bits in opposite directions at fixed weight.
    cancelled = 0
    for t, c in sets.items():
        if t.count(0) == t.count(1) > 0:
            cancelled += c
    assert cancelled > 0
    print("rows, repeated addresses, distinct multisets", total, repeats, len(sets))
    print("backgrounds, least best threshold distance, cancelling rows",
          len(backgrounds), Fraction(least, total), cancelled)


def budget():
    cases = 0
    for b in range(1, 8193):
        # Upper envelope for any log-distance path.
        u = Fraction(b)
        paid = steps = 0
        while u > 32:
            paid += u
            steps += 1
            u = u/2 + 8
        assert paid <= 4*b and steps <= 4*(b+1).bit_length()
        cases += 1
    return cases


if __name__ == "__main__":
    print("parity bias bounds", bias())
    separation()
    print("logarithmic budgets", budget())
