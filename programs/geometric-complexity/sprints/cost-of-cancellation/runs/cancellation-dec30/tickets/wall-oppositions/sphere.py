"""Exact tests of clipping, complement padding, strict signals and soft thresholds."""

from fractions import Fraction as F
from itertools import product


def clip(coeff, m):
    samples = [sum(c * i**k for k, c in enumerate(coeff)) for i in range(1, m + 1)]
    divisor = sorted(map(abs, samples))[len(coeff) - 1]
    assert divisor > 0
    return tuple(min(F(1), max(F(-1), F(x, divisor))) for x in samples)


def sphere():
    m, count = 11, 0
    for d in range(5):
        for p in product(range(-2, 3), repeat=d + 1):
            if not any(p):
                continue
            y = clip(p, m)
            assert clip(tuple(-x for x in p), m) == tuple(-v for v in y)
            assert sum(abs(v) < 1 for v in y) <= d
            assert sum((v < 0) != (w < 0) for v, w in zip(y, y[1:])) <= d
            count += 1
    return count


def padding():
    # An easy instance with B=4. Test both signs, ties and variable deficits.
    B = 4
    count = 0
    for y in product((F(-1), F(-1, 2), F(0), F(1, 3), F(1)), repeat=4):
        if sum(abs(v) < 1 for v in y) > B // 4:
            continue
        for bits in product((0, 1), repeat=4):
            z = [x * int(v >= 0) for x, v in zip(bits, y, strict=True)]
            for marked in product((0, 1), repeat=4):
                w = [j for j in range(4) if marked[j]]
                raw = sum(y[j] * (2 * z[j] - bits[j]) for j in w)
                assert raw == sum(abs(y[j]) * bits[j] for j in w)
                a = [1 - abs(y[j]) for j in w]
                extra = sum((1 - abs(y[j])) * (1 - bits[j]) for j in w)
                for gap in (0, F(1, 3), F(B, 4)):
                    slack = F(3 * B, 2) - raw + gap
                    constant = F(B, 2) - gap - sum(a)
                    assert min(slack, constant, extra) >= 0
                    assert slack + extra + constant == 2 * B - sum(bits[j] for j in w)
                    count += 1
    return count


def signal(a, b):
    return min(max(0, a), max(0, -b)) - min(max(0, b), max(0, -a))


def threshold(v, d):
    floor = sorted(map(abs, v), reverse=True)[d]
    return tuple(max(0, x - floor) - max(0, -x - floor) for x in v)


def sparse():
    for a, b in product(range(-4, 5), repeat=2):
        s = signal(a, b)
        assert s == -signal(b, a)
        assert (s != 0) == (a * b < 0)
        if a * b < 0:
            assert abs(s) == min(abs(a), abs(b))
    count = 0
    for v in product(range(-2, 3), repeat=6):
        if not any(v):
            continue
        for d in range(1, len(v)):
            u = threshold(v, d)
            assert sum(x != 0 for x in u) <= d
            assert threshold(tuple(-x for x in v), d) == tuple(-x for x in u)
            if not any(u):
                w = sorted(map(abs, v), reverse=True)
                assert w[d] == w[0] > 0
                assert 2 * sum(w[(d+1)//2:]) >= sum(w)
            count += 1
    return count


if __name__ == "__main__":
    print("polynomials", sphere())
    print("translated slacks", padding())
    print("threshold cases", sparse())
