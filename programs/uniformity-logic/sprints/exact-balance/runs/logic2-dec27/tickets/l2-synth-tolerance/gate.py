"""Outward-rounded dyadic checks of the finite two-threshold calculation."""
from collections import Counter
from functools import cache
from itertools import product


def times(a, b, bits):
    # Endpoints are integers in units of 2^-bits.
    x, y = a
    z, w = b
    return (x*z) >> bits, -((-y*w) >> bits)


@cache
def power(base, m, bits):
    r, f = (1 << bits,)*2, (base,)*2
    while m:
        if m % 2:
            r = times(r, f, bits)
        m //= 2
        f = times(f, f, bits)
    return r


@cache
def median(v, k, bits):
    unit = 1 << bits
    assert 0 < 2*v <= unit
    powers = [(unit-v,)*2]
    for _ in range(5*k):
        powers.append(times(powers[-1], powers[-1], bits))
    m, acc = 0, (unit, unit)
    for i in reversed(range(len(powers))):
        trial = times(acc, powers[i], bits)
        if 2*trial[0] >= unit:
            m += 1 << i
            acc = trial
        else:
            assert 2*trial[1] < unit  # never decide an ambiguous comparison
    assert m*v <= unit and 1 <= m <= 32**k
    assert 2*power(unit-v, m, bits)[0] >= unit
    assert 2*power(unit-v, m+1, bits)[1] < unit
    return m


def check(n, profile, k):
    # profile counts the pairs 00,01,10,11 on n equiprobable addresses.
    a, b, c, d = profile
    flip = d > a
    if flip:
        a, b, c, d = d, c, b, a
    x, y = sorted((c+d, b+d))
    assert n <= 32*y and 4*y <= 3*n and 32*d <= 31*y
    bits = 10*k+128
    unit = 1 << bits
    def hit(h):
        return h**k * (unit // n**k)
    u, v, t = map(hit, (x, y, d))
    e = 31**k * (unit >> (5*k))
    assert v <= e and t*unit <= v*e
    m = median(v, k, bits)
    p, q, r = (power(w, m, bits) for w in (unit-u, unit-v, unit-u-v+t))
    lower = p[0]+q[0]-2*r[1]
    assert 2*lower > unit-6*e
    if k == 256:
        assert 1000*lower > 499*unit
    return flip, int(10**6*lower // unit)


def profiles():
    stats, floors = Counter(), {}
    for n, widths in ((16, (3, 9, 32, 256)), (32, (3, 9))):
        for changes in range(n//16, n//2+1):
            for d in range(n-changes+1):
                for b in range(changes+1):
                    c = changes-b
                    for k in widths:
                        flip, value = check(n, (n-changes-d, b, c, d), k)
                        stats["all"] += 1
                        stats["dual"] += flip
                        stats["equal"] += b == c
                        stats["nested"] += min(b, c) == 0
                        floors[k] = min(floors.get(k, 10**6), value)
    print("joint laws with widths", dict(stats))
    print("least certified distance in millionths", floors)


def direct():
    # Check both actual gate wirings, including repeated positions.
    k, m = 2, 3
    def gate(vals, dual):
        inside, outside = (any, all) if dual else (all, any)
        return outside(inside(vals[i:i+k]) for i in range(0, m*k, k))
    seen = 0
    for a, b, c in product(range(5), repeat=3):
        d = 4-a-b-c
        if d < 0:
            continue
        points = [(0, 0)]*a + [(0, 1)]*b + [(1, 0)]*c + [(1, 1)]*d
        for dual in (False, True):
            diff = 0
            for draws in product(points, repeat=k*m):
                u, v = zip(*draws)
                diff += gate(u, dual) != gate(v, dual)
            x, y, z = (b+a, c+a, a) if dual else (c+d, b+d, d)
            assert diff == ((4**k-x**k)**m + (4**k-y**k)**m
                            - 2*(4**k-x**k-y**k+z**k)**m)
            seen += 1
    print("direct gates and sampled tuples", seen, seen * 4**(k*m))


if __name__ == "__main__":
    direct()
    profiles()
