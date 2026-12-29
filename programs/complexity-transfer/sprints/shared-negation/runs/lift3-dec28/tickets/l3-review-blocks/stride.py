"""Finite controls on refresh selection, in-block alignment and size rounding."""
from collections import Counter
from fractions import Fraction
from math import isqrt

COUNTS = Counter()


def route(n, s):
    # The two groups presented to the shifter have 2s bits. Pack all 2s
    # one-hot input words at every possible old rank into a truth table.
    # Use positive AND and OR after the source rails and rank flags exist.
    m = 2*s
    ranks = range(n+1)
    block = (1 << m) - 1
    rank = [block << (r*m) for r in ranks]
    all_rows = (1 << ((n+1)*m)) - 1
    hot = [sum(1 << (i+r*m) for r in ranks) for i in range(m)]
    rails = [(all_rows ^ flag, flag) for flag in hot]
    groups = {}
    for r in ranks:
        group = (r + 8*s) // s
        groups[group] = groups.get(group, 0) | rank[r]
    for r in ranks:
        assert [g for g in groups if groups[g] & rank[r]] == [(r+8*s)//s]
    stages = (s-1).bit_length()
    shifts = 0
    selection = 0
    for digit in range(stages):
        bit = 1 << digit
        flags = [0, 0]
        for r in ranks:
            value = ((r + 8*s) % s) >> digit & 1
            flags[value] |= rank[r]
            selection += 1
        assert not flags[0] & flags[1] and flags[0] | flags[1] == all_rows
        padded = rails + [(all_rows, 0)]*bit
        rails = [tuple((flags[0] & rails[i][v]) | (flags[1] & padded[i+bit][v])
                       for v in (0, 1)) for i in range(m)]
        shifts += m * 2 * 3
    assert selection == (n+1)*stages and shifts == 12*s*stages
    N = 4*s*((n + 11*s + 4*s-1)//(4*s))
    for r in ranks:
        group, off = divmod(r + 8*s, s)
        assert (group+2)*s <= N
        for i in range(s):
            zero, one = (v & rank[r] for v in rails[i])
            assert one == 1 << (r*m+off+i) and one | zero == rank[r] and not one & zero
            assert group*s + off + i + 1 == r + 8*s + i + 1
            COUNTS['selected_coordinates'] += 1
            COUNTS['second_group'] += (off+i >= s)


def carry(s, h):
    # Positions are positive absolute coordinate numbers. Bits of an image
    # are represented symbolically by (position, subset of added columns).
    # The columns start contributing exactly when selected on an increment.
    width = 8*s
    def data(r, remaining, subset):
        return tuple((i, subset) for i in range(r-width+1, r+width+remaining+1))
    states = {(r, 0): (data(r, s, 0), {r}) for r in range(width, width+s+1)}
    for t in range(h):
        nxt = {}
        for (r, subset), (row, starts) in states.items():
            for inc, take in ((0, 0), (1, 0), (1, 1)):
                new = r+inc
                mask = take << t
                entry = (new, subset | mask)
                # Copy drops the last coordinate. Increment drops the first.
                payload = tuple((i, z | mask) for i, z in (row[1:] if inc else row[:-1]))
                assert payload == data(new, s-t-1, subset | mask)
                if entry in nxt:
                    saved, old = nxt[entry]
                    assert saved == payload
                    if starts - old:
                        COUNTS['distinct_entrances'] += 1
                    old.update(starts)
                else:
                    nxt[entry] = (payload, set(starts))
                COUNTS['payloads'] += 1
        states = nxt
    for (r, subset), (row, _) in states.items():
        assert row[:2*width] == data(r, 0, subset)
        COUNTS['short_tail'] += h < s


def largest(b, limit):
    s, p = 1, 1
    while s*b <= limit:
        s *= b
        p *= 16*b
    return s, p


def price(k):
    n = 1 << k
    u = k+1
    b = isqrt(u-1)+1
    t, p2 = largest(b, 1 << (k//3))
    # Correct the cube-root floor for exponents not divisible by three.
    while (b*t)**3 <= n:
        t *= b
        p2 *= 16*b
    assert t**3 <= n < (b*t)**3 and u*u <= t and p2 <= n
    # Clear denominators to compare the exact leading terms.
    assert (n**4 + n**3*t**3)**3 <= (b+1)**3 * t**3 * n**11
    for g in sorted({16, k//3, k//2, k-1, k, k-6*u.bit_length(), k-7*u.bit_length()}):
        if g < 16:
            continue
        R = 1 << g
        root = isqrt(n//R)
        s, p = largest(b, max(u**3, root))
        assert u**2 <= s and s**2 <= n and 16*s <= p <= n
        assert (n**4*R + n**3*s*s*R**2)**2 <= (b+u**3)**2 * s*s * n**7 * R**3
        COUNTS['floor_active'] += root < u**3
        COUNTS['widths'] += 1


if __name__ == '__main__':
    for s in (2, 3, 4, 5, 7, 8, 9, 15, 16, 25):
        for n in (2*s, 3*s+1, 5*s-1):
            route(n, s)
    for s in range(2, 9):
        for h in {1, s-1, s}:
            carry(s, h)
    for k in range(128, 2049, 19):
        price(k)
    for base, cost in ((Fraction(7, 2), Fraction(3, 2)), (Fraction(11, 3), 1)):
        for cap in [Fraction(15, 4), 4, 8]:
            assert cap > base + Fraction(cost, 24)
    assert all(COUNTS[x] for x in ('floor_active', 'distinct_entrances', 'short_tail',
                                   'second_group'))
    print('Shifts and costs', dict(COUNTS))
