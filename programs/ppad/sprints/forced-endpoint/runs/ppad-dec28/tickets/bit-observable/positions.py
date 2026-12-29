"""Small rotation check and exact rational calculations for positions.md."""
from fractions import Fraction
from itertools import product
from math import factorial, gcd, prod

from lists import packed


def arithmetic(k, q):
    d = q**(k-1)*factorial(k-1)
    periods = [1+d+j*q for j in range(k)]
    weights = [prod(Fraction(1+j*q, q*(j-i)) for j in range(k) if i != j)
               for i in range(k)]
    assert all((w*d).denominator == 1 for w in weights)
    for pattern in product((0, 1), repeat=k):
        if len(set(pattern)) == 2:
            assert sum(b*w for b, w in zip(pattern, weights)).denominator > 1
    assert all(gcd(p, s) == 1 for p in periods for s in periods if p != s)
    first = next(t for t in range(2, prod(periods)+1) if all(t % p < 2 for p in periods))
    print(f"K={k}, periods={periods}, first simultaneous return={first}")
    return periods


def rotations(periods):
    # Three leading bits are colour, tag and the altered predecessor coordinate.
    m = 3 + 2*sum(periods)
    raw, full = packed(m)
    groups, base = [], 3
    for p in periods:
        for kind in (0, 1):
            start = base
            base += p
            groups.append((start, p, kind))

    def f(kind, t, p):
        return int(t % p >= 2) if kind == 0 else int(t % p == 0)

    def vertex(t):
        v = 2 if t else 0
        for start, p, kind in groups:
            for r in range(p):
                v |= (f(kind, t-r, p) ^ f(kind, -r, p)) << (start+r)
        return v

    def rotate(values, step, start, p, kind, r):
        j = (r-step) % p
        mask = full if f(kind, -j, p) != f(kind, -r, p) else 0
        return values[start+j] ^ mask

    s = [0, full, 0]
    for start, p, kind in groups:
        s.extend(rotate(raw, 1, start, p, kind, j) for j in range(p))

    for stop in range(2, 6):
        def predecessor(values):
            tag, detector = 0, full
            cols = []
            for start, p, kind in groups:
                if kind == 0:
                    tag |= values[start]
                else:
                    r = stop % p
                    detector &= values[start+r] ^ (full if r == 0 else 0)
                cols.extend(values[1] & rotate(values, -1, start, p, kind, j)
                            for j in range(p))
            return [0, tag, detector] + cols

        def compose(cols, target):
            matches = full
            for a, b in zip(cols, target):
                matches &= full ^ (a ^ b)
            return matches

        tails = compose(predecessor(s), raw)
        assert all(col & 1 == 0 for col in predecessor(raw))
        assert s[0] == 0 and tails & raw[0] == 0
        for t in range(stop):
            v = vertex(t)
            assert sum(((col >> v) & 1) << j for j, col in enumerate(s)) == vertex(t+1)
            assert ((tails >> v) & 1) == (t+1 != stop)
        print(f"stop at time {stop-1}, blue tails={tails.bit_count()}, red tails=0")


if __name__ == "__main__":
    rotations(arithmetic(2, 2))
    arithmetic(3, 6)
