"""Exact integer interval checks. Run with python3.13 -B."""
from fractions import Fraction
from itertools import product


def val(w, x):
    return w[0] + sum(a*b for a, b in zip(w[1:], x))


def crossing(w, x):
    levels = max(abs(a).bit_length() for a in w)
    result = None
    prev = val(tuple(a >> levels for a in w), x)
    assert prev <= 0
    for s in reversed(range(levels)):
        now = val(tuple(a >> s for a in w), x)
        assert 0 <= now - 2*prev <= len(w)
        if prev <= 0 < now:
            assert result is None and -len(w) <= prev and now <= len(w)
            result = (s, prev, now)
        prev = now
    assert (result is not None) == (val(w, x) > 0)
    return result


def penalty(w, tag, x):
    s, prev, now = tag
    return ((val(tuple(a >> (s+1) for a in w), x) - prev)**2
            + (val(tuple(a >> s for a in w), x) - now)**2)


def sweep():
    count = 0
    for w in product(range(-6, 7), repeat=4):
        for x in product((0, 1), repeat=3):
            tag = crossing(w, x)
            if tag is not None:
                assert penalty(w, tag, x) == 0
            count += 1
    return count


def interval(w, l, r, left, right, check_mass=False):
    # The interval endpoints and weights share an arbitrary positive scale.
    lo = (int(left)-l, *w)
    hi = (r+int(right), *(-a for a in w))
    n = len(w)
    cube = list(product((0, 1), repeat=n))
    tags = set()
    ok = {}
    for x in cube:
        a, b = crossing(lo, x), crossing(hi, x)
        total = sum(i*j for i, j in zip(w, x))
        ok[x] = (l < total or (left and l == total)) and (
            total < r or (right and r == total))
        if a is not None and b is not None:
            tags.add((a, b))
    hits = dict.fromkeys(cube, 0)
    for a, b in tags:
        penalties = {}
        for x in cube:
            penalties[x] = penalty(lo, a, x) + penalty(hi, b, x)
            hits[x] += penalties[x] == 0
        # Every penalty has no terms of degree above two.
        for j in range(n):
            for x in cube:
                if x[j]:
                    penalties[x] -= penalties[x[:j] + (0,) + x[j+1:]]
        assert all(not v or sum(x) <= 2 for x, v in penalties.items())
    assert all(hits[x] == int(ok[x]) for x in cube)
    if check_mass:
        # The unrestricted law can concentrate nearly entirely outside.
        q = {x: 220*x[0]+7*x[1]*x[2]-4*x[3] for x in cube}
        scale = 1 << (max(q.values()) - min(q.values()) + n + 10)
        base = {x: Fraction(2) ** q[x] for x in cube}
        target = sum(v for x, v in base.items() if ok[x])
        assert 0 < target * 2**200 < sum(base.values())
        mix = dict.fromkeys(cube, Fraction(0))
        for a, b in tags:
            part = {x: base[x] / scale**(penalty(lo, a, x) + penalty(hi, b, x))
                    for x in cube}
            mass = sum(base[x] for x in cube if part[x] == base[x])
            z = sum(part.values())
            for x in cube:
                mix[x] += mass / target * part[x] / z
        assert sum(mix.values()) == 1
        tv = sum(abs(mix[x] - ok[x]*base[x]/target) for x in cube)/2
        assert 0 < tv < Fraction(1, 1024)
    return len(tags)


if __name__ == "__main__":
    print("Signed threshold checks", sweep())
    count = 0
    cells = 0
    for l in range(-6, 7):
        for r in range(l, 7):
            for left, right in product((False, True), repeat=2):
                cells += interval((-3, 0, 2, 2, 4), l, r, left, right)
                count += 1
    print("Intervals and nonempty cells", count, cells)
    huge = 2**2048
    # Equivalently divide all weights and endpoints by 2^2048.
    print("Narrow threshold cells", interval((huge, -huge+1, -3, 2), 0, 1, True, True))
    print("Rare-law cells", interval((6, 1, 1, -1), -1, 1, True, True, True))
