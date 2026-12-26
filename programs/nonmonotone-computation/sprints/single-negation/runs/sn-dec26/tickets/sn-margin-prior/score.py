"""Exact finite controls for pair.md. Standard library, deterministic."""
from fractions import Fraction as F
from itertools import product
from math import exp

def value(a, b):
    d = min(a + b, 2 - a - b)
    g = a - b
    if not d:
        assert g == 0
        return g, d, F(0)
    return g, d, max(F(0), g)**2 / d


def grids():
    tested = 0
    for n in range(1, 41):
        for i, j in product(range(n + 1), repeat=2):
            a, b = F(i, n), F(j, n)
            g, d, v = value(a, b)
            assert abs(g) <= d and 0 <= v <= max(g, 0)
            reverse = b*(1-a)
            worst = min(1-a, b)
            assert g + 2*worst == d <= 2*(g + 2*reverse)
            for e in (F(1), F(1, 2), F(1, 3), F(1, 8), F(1, 32)):
                assert e*(g-e*reverse) <= 9*v/4
                assert g-e*reverse <= (1+e/4)*g - e*worst/2
            if g > 0:
                assert (g/d)*(g-(g/d)*worst) >= v/2
                t = F(1, 2)
                while 2 * t * d > g:
                    t /= 2
                assert g <= 4 * t * d and t*g - d*t*t >= v/8
            tested += 1
    for i in range(-512, 513):
        x = i / 1024
        assert exp(-x) <= 1 - x + x*x
    # Equal raw drop, different confidence scores.
    for k in range(2, 12):
        g = F(1, 2**k)
        assert value(g, 0)[2] == g
        assert value((1+g)/2, (1-g)/2)[2] == g*g
        assert value(0, g)[2] == 0
    return tested


def monotone():
    words = range(8)
    return [tuple((code >> x) & 1 for x in words) for code in range(256)
            if all(code >> x & 1 <= code >> (x | 1 << b) & 1
                   for x in words for b in range(3))]


def h(w):
    return w.bit_count() >= 2


# Skewed laws keep both signs of conditional differences.
Y, Z = (3, 3, 5), (4, 4, 1)


def totals(draw):
    gap = den = score = out = guards = F(0)
    neg = 0
    one = one_d = one_i = F(0)
    slack = F(1) + draw((0, 0, 0))[0]
    for i in range(3):
        scale = F(1, 3**(i+1))
        for prev in product(Z, repeat=i):
            rows = [draw(prev + (x,) + (0,)*(2-i)) for x in Y + Z]
            base = draw(prev+(0,)*(3-i))[0]
            tests = [row[2+base] for row in rows]
            got, d, v = value(F(sum(tests[:3]), 3), F(sum(tests[3:]), 3))
            one += 3*scale*got
            one_d += 3*scale*d
            one_i += 3*scale*v
            for j, (g, y, lo, hi) in enumerate(rows):
                assert g >= base and tests[j] == y + (g-base)*(1-y)
                slack += scale*(g-base)*((1-y) if j < 3 else y)
                if i == 2 and j >= 3:
                    slack -= scale*g
            for j, vals in enumerate(zip(*rows)):
                q = F(sum(vals[:3]), 3)
                r = F(sum(vals[3:]), 3)
                if j == 0:
                    guards += 3*scale*(r-q)
                elif j == 1:
                    out += 3*scale*(q-r)
                else:
                    g, d, v = value(q, r)
                    gap += 3*scale*g
                    den += 3*scale*d
                    score += 3*scale*v
                    neg += g < 0
    assert gap == out - guards and guards <= 1
    assert gap <= den <= 6 and max(gap, 0)**2 <= den*score
    assert one == out - 1 + slack and slack >= 0
    assert max(one, 0)**2 <= one_d*one_i
    return (gap, den, score, out, guards, one, one_d, one_i, slack), neg


def triple():
    tabs = monotone()
    assert len(tabs) == 20
    # h is majority on three bits. F is the OR of three disjoint copies.
    exact, _ = totals(lambda w: (0, int(any(map(h, w))), int(any(map(h, w))), 0))
    tests = negatives = nonmonotone = 0
    for g, a, b in product(tabs, repeat=3):
        if any(j > k for j, k in zip(a, b)):
            continue
        maps = (tabs[1+tests%18], tabs[1+(tests//7)%18], tabs[1+(tests//23)%18])
        table = tuple(a[v] if g[v] else b[v] for v in range(8))
        nonmonotone += table not in tabs

        def draw(w):
            v = sum(f[x] << j for j, (f, x) in enumerate(zip(maps, w)))
            u, y = g[v], table[v]
            return u, y, (u | b[v]), (u & a[v])

        test, neg = totals(draw)
        negatives += neg
        # The law with 3/4 on the exact positive circuit has excess at least 1/12.
        gap, den, score, out, guards, total, small, info, rem = ((3*x+y)/4 for x, y in zip(exact, test))
        assert out >= F(3, 2)
        assert gap >= F(1, 2) + (1-guards)
        assert gap**2 <= den*score and score >= F(6, 144)
        assert total >= F(1,2) + rem and total**2 <= small*info
        tests += 1
    assert nonmonotone and negatives
    return tests, nonmonotone, negatives


def binary_carry(bits, powers, target):
    carry = 0
    k = (sum(1 << p for p in powers)).bit_length()
    offset = 2**k - target
    for j in range(k):
        present = [b for b, p in zip(bits, powers) if j == p]
        ordered = sorted(present + [1]*carry + [(offset >> j) & 1], reverse=True)
        carry = sum(ordered[1::2])
    return carry


def thresholds():
    tests = 0
    for powers in [(0, 0, 0), (4, 2, 1, 0, 3), (0, 3, 0, 3, 0, 0),
                   (1, 4, 1, 3, 2, 3, 0), (0, 4, 2, 0, 1, 2, 2, 4)]:
        for bits in product(range(2), repeat=len(powers)):
            for t in range(1, sum(1 << p for p in powers)+1):
                assert binary_carry(bits, powers, t) == (sum(b << p for b, p in zip(bits, powers)) >= t)
                tests += 1
    return tests


if __name__ == "__main__":
    print("Rate pairs", grids())
    print("Three-block laws, nonmonotone tables, adverse conditional drops", *triple())
    print("Dyadic threshold inputs", thresholds())
