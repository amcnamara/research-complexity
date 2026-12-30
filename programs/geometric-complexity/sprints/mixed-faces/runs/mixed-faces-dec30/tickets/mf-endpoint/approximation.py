"""Replay the common arc assignments and the indicator approximation."""
from fractions import Fraction as F
from math import isqrt

from degree import chebyshev
from isolation import graph


def literal_assignments(m):
    # A leaf lists a zero bit. An upper endpoint in range() is exclusive.
    def charge(a, b):
        if a == 's' and b == 't':
            return [(i, 1) for i in range(m)]
        if a == 's':
            return [(i, 1) for i in range(b[1])] + [(b[1], 0)]
        if b == 't':
            return [(i, 1) for i in range(a[1]+1, m)]
        if len(b) == 3:
            split = (b[1]+b[2])//2
            return [(i, 1) for i in range(a[1]+1, split)]
        split = (a[1]+a[2])//2
        return [(i, 1) for i in range(split, b[1])] + [(b[1], 0)]

    outgoing = {}
    for a, b in graph(m):
        outgoing.setdefault(a, []).append((b, charge(a, b)))
    count = 0

    def visit(u, zeros, costs):
        nonlocal count
        if u == 't':
            # For each word every bit has one literal on just one arc.
            # Any linear combination therefore gives the full price.
            expected = [(i, int(i not in zeros)) for i in range(m)]
            assert sorted(costs) == expected
            count += 1
            return
        for v, literals in outgoing[u]:
            nxt = zeros | {v[1]} if v != 't' and len(v) == 2 else zeros
            visit(v, nxt, costs+literals)

    visit('s', set(), [])
    return count


def approx(m):
    k = isqrt(8*(m-1)-1)+1
    denom = chebyshev(k, F(m+1, m-1))
    assert denom >= 17
    for h in range(1, m+1):
        r = chebyshev(k, F(m+1-2*h, m-1))/denom
        assert abs(r) <= F(1, 16)
    return m


if __name__ == "__main__":
    print("path literal assignments", sum(literal_assignments(m) for m in range(1, 15)))
    print("nonzero deletion layers", sum(approx(m) for m in range(2, 100)))
