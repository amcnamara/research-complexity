"""Finite checks for the cubic separation. Run with python3 -B and assertions on."""
from collections import Counter
from itertools import combinations, product
from math import isqrt


def log_size(t):
    return (t + 1).bit_length()


def check_clock():
    # R and L are one-cell moves, 0 and 1 are writes, ? submits, . idles.
    # The last operation can be a terminal transition. No operation after it.
    def qualifies(ops, power, horizon, space=None):
        t = len(ops)
        s = log_size(t) ** power if space is None else space(t)
        length = log_size(t) ** 2
        if t > horizon or s == 0:
            return False
        pos = pending = 0
        for op in ops:
            if op == "R":
                pos += 1
            elif op == "L":
                pos = max(0, pos - 1)
            elif op in "01":
                pending += 1
            elif op == "?":
                pending = 0
            else:
                assert op == "."
            if pos >= s or pending > length:
                return False
        return True

    tests = [
        ("", 2, 0, True),
        ("?", 3, 1, True),
        ("R" * 35, 2, 35, True),
        ("R" * 36, 2, 63, False),  # 37th cell on the last move
        ("R" * 36, 3, 36, True),
        ("R" * 36 + "." * 27, 2, 63, True),
        ("R" * 18 + "?" + "R" * 18, 2, 63, False),
        ("R" * 1330, 3, 1330, True),
        ("R" * 1331, 3, 2047, False),
        ("R" * 1331 + "." * 716, 3, 2047, True),
    ]
    for p in (2, 3):
        tests += [
            ("1" * 36, p, 36, True),
            ("1" * 37, p, 63, False),
            ("0" * 37 + "?", p, 63, False),
            ("0" * 37 + "?" + "." * 25, p, 63, True),
            ("1" * 36 + "?" + "1" * 36, p, 73, True),
            ("1" * 36 + "?" + "1" * 36, p, 72, False),
        ]
    for ops, p, n, expected in tests:
        assert qualifies(ops, p, n) == expected, (len(ops), p, n)

    def spike(t):
        return log_size(t) ** 3 if t == 36 else log_size(t) ** 2

    assert qualifies("R" * 36, 3, 37, spike)
    assert not qualifies("R" * 36 + ".", 3, 37, spike)
    assert not qualifies("", 2, 0, lambda _: 0)
    print("Actual-time and terminal tests", len(tests) + 3)


def check_prefixes():
    # k=4, r=1, three transitions at a common state. All tuples have
    # vertex a. The other three labels each identify the tuple.
    T, B = 3, 32
    assert B > 3 * T * T
    family = range(B)
    a = (0, 0)

    def selected(x):
        return {a, (1, x), (2, x), (3, x)}

    # For row y the original walk asks yes on (a,b_y), no on
    # (a,b_{y+1}) and yes on (a,c_y). All these answers hold on C_y.
    def nxt(y):
        return (y + 1) % B

    def verify(rows, denom, s, x):
        # Tuples encode (positive endpoints other than a, negative
        # endpoints other than a). The positive graph is a star.
        assert len(rows) <= denom
        assert len(rows) * B >= denom * (B - 3*s*T)
        counts = Counter()
        for yes, no in rows:
            assert len(yes) + len(no) == s
            assert not set(yes).intersection(no)
            assert not selected(x).intersection(no)
            assert not selected(x).intersection(yes)
            counts.update({a, *yes})
        assert all(n*B <= s*denom for v, n in counts.items() if v not in selected(x))

    def receive(rows, x):
        return [(yes, no) for yes, no in rows
                if not selected(x).intersection(yes + no)]

    first = [(((1, y),), ()) for y in family]
    second = []
    conflicts = 0
    for y in family:
        received = receive(first, y)
        verify(received, B, 1, y)
        for yes, _ in received:
            forbidden = (1, nxt(y))
            if forbidden in yes:
                # This would contradict the later negative probe despite
                # the preceding clean transfer and small live intersection.
                conflicts += 1
                continue
            second.append((yes, (forbidden,)))
    assert conflicts == B and len(second) == B * (B - 2)

    third = []
    for y in family:
        received = receive(second, y)
        assert len(second) - len(received) == 2 * (B - 2)
        verify(received, B**2, 2, y)
        for yes, no in received:
            third.append((yes + ((2, y),), no))
    assert len(third) == B * (B - 2)**2
    # The temporary intersection has size two. Changing recipients
    # restores the live set to the one common vertex.
    final = receive(third, 0)
    verify(final, B**3, 3, 0)
    print("Contradictions removed, surviving rows and denominator",
          conflicts, len(final), B**3)


def check_history():
    # Both types directly access the block. A pair is a canonical edge
    # between tagged labels. Colors of the background vertices can be
    # reused on every disjoint two-colorable addition.
    def triangle(x):
        return tuple(combinations(tuple(enumerate(x)), 2))

    a, b, c = triangle((0, 0, 0))
    pool = range(1, 6)
    direct = triangle((5, 5, 5))[0]
    special = [triangle((i, i, i)) for i in (1, 2)]

    def summaries(data):
        h = []
        h.append(a in data and c not in data)                 # cubic yes
        h.append(h[0] and b in data)                          # square yes
        h.append(h[1] and all(e in data for e in special[0])) # cubic no
        h.append(h[2] or all(e in data for e in special[1]))  # square no
        h.append(h[1] and not h[3] and c not in data)          # cubic yes
        h.append(h[4] and h[0] and not h[2])                  # square yes
        return tuple(h)

    def transcript(data):
        bits = summaries(data)
        obs = [bits[5]]
        if obs[0]:
            obs.append(direct in data)
        obs.append(bits[3 if obs[-1] else 4])
        return tuple(obs)

    base = {a, b}
    old = summaries(base)
    assert old == (True, True, False, False, True, True)
    assert summaries(base | {c}) != old
    assert summaries(base | set(special[0]))[3]  # imported by shorter answer
    assert transcript(base | {direct}) != transcript(base)
    # Check every extension on each special triangle other than the
    # triangle itself. The alternatives are all two-colorable.
    for mask in range(7):
        for edges in special:
            extra = {e for j, e in enumerate(edges) if (mask >> j) & 1}
            assert summaries(base | extra) == old

    stable = exceptional = removed = 0
    for x in product(pool, repeat=3):
        if any(v in direct for v in enumerate(x)):
            removed += 1
            continue
        new = base | set(triangle(x))
        if summaries(new) != old:
            assert x in ((1, 1, 1), (2, 2, 2))
            exceptional += 1
        else:
            assert transcript(new) == transcript(base)
            stable += 1
    assert (removed, exceptional, stable) == (45, 2, 78)
    print("Direct exclusions, summary exclusions, stable tuples",
          removed, exceptional, stable)


def check_scales():
    counts = [0, 0]
    for ell in range(2, 2001):
        # N is the largest integer with L(N) = ell.
        n = (1 << ell) - 2
        assert log_size(n) == ell
        h = isqrt(ell**3)
        assert h*h <= ell**3 < (h+1)**2
        if h < 8:
            continue
        assert h <= ell**2 and 35*h + h + 6 <= 37*h
        assert h*(16*h+2) + 2 <= 40*ell**3
        # Binary logarithms of the two sides of Cubic.short.
        left = 32*h + 4*h*(h-2) + h*h + h + 4*h
        assert left == 5*h*h + 29*h < 16*h*h
        assert 4*(1 << (2*h)) < (1 << (16*h))
        counts[0] += 1
        for p, factor in product([2, 3], [1, 2, 23, 40, 120]):
            bits = factor * ell**p
            e = 1 + isqrt(bits-1)
            for cut in [e-1, e, e+1, h]:
                assert (e < cut) == (bits <= (cut-1)**2)
                if e < cut:
                    assert bits < cut**2
                counts[1] += 1
    print("Cubic scales and width cutoffs", *counts)


def check_gap():
    # Independently count charged moves, including the scan on zero.
    def delay(v):
        width = max(1, v.bit_length())
        ops = width + 1
        for value in range(1, v+1):
            z = (value & -value).bit_length() - 1
            ops += 2*z + 2
        assert ops == 4*v - 2*v.bit_count() + width + 1
        return ops, width

    for v in range(600):
        cost, w = delay(v)
        for rem in range(4):
            assert abs(cost - (4*v + rem)) <= w + 3
    pairs = 0
    for a, c in product(range(1, 8), (1, 13, 1000)):
        for n in range(isqrt(2*c*(2**a) + 2), isqrt(2*c*(2**a) + 2) + 80):
            h = (n+2)**(a+3)
            nxt = (n+3)**(a+3)
            middle = (h+nxt)//2
            assert h + c*(n+2)**a <= middle < nxt - c*(n+3)**a
            pairs += 1
    print("Countdown targets and adjacent time bands", 2400, pairs)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_clock()
    check_prefixes()
    check_history()
    check_scales()
    check_gap()
