"""Signed collective counts. Integer base-two scores and exact ratio tests."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

L = 10


def masks(d):
    for a in range(d):
        others = [b for b in range(d) if a != b]
        for j in range(3):
            yield (1 << a) + sum(1 << b for b in others[j::3])


def code(x, ms):
    return tuple(int(x & mask == mask) for mask in ms)


def cubic(s):
    return sum(a*b*c for a, b, c in zip(*[iter(s)]*3))


def true(s):
    return cubic(s) - L*sum(a**4 for a in s)


def rival(s):
    return -(L-1)*sum(a*a for a in s)


def fit_step(s, u, full_change):
    z = full_change
    for (a, b, c), (i, j, k) in zip(zip(*[iter(s)]*3), zip(*[iter(u)]*3)):
        z += i*b*c + a*j*c + a*b*k + i*j*c + i*b*k + a*j*k
    z -= L*sum((4*a**3+4*a)*v+(6*a*a+1)*v*v for a, v in zip(s, u))
    return z


def run(d, blocks, samples=0):
    ms = tuple(masks(d))
    assert 2*max(b.bit_count() for b in ms) < d
    all_ones = (1 << d)-1
    codes = [code(x, ms) for x in range(1 << d)]
    rng = Random(d)
    if samples:
        words = (tuple(rng.randrange(1 << d) for _ in range(blocks))
                 for _ in range(samples))
    else:
        words = product(range(1 << d), repeat=blocks)
    hist = Counter()
    signs = [(-1)**i for i in range(blocks)]
    zt = zq = changes = 0
    for w in words:
        s = tuple(sum(e*c for e, c in zip(signs, col))
                  for col in zip(*(codes[x] for x in w)))
        t, q = true(s), rival(s)
        assert t <= q
        if not samples:
            hist[s] += 1
            zt += Fraction(2)**t
            zq += Fraction(2)**q
        for x, e in zip(w, signs):
            for a in range(d):
                y = x ^ (1 << a)
                dw = e*((y == all_ones)-(x == all_ones))
                u = tuple(e*(j-i) for i, j in zip(codes[x], codes[y]))
                sn = tuple(i+j for i, j in zip(s, u))
                assert cubic(u) == dw
                assert true(sn)-t == fit_step(s, u, dw)
                changes += 1
    if hist:
        assert max(hist.values()) == hist[(0,)*len(ms)]
        assert 1 < zq/zt <= (1+Fraction(2, 2**(L-1)-1))**(3*d)
    return changes, len(hist)


if __name__ == "__main__":
    for order in range(3, 21):
        pays = 2*max(b.bit_count() for b in masks(order)) >= order
        assert pays == (order <= 6 or order == 8)
    print("all 7, edges and fibers", run(7, 2))
    for order in (9, 10, 11):
        print("sample", order, run(order, 6, 128)[0])
