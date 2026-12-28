"""Finite tests for the band fit and delayed literal control."""
from collections import defaultdict
from itertools import product
from math import isqrt

from windows import aliases, intervals, size


def cumulative(marks, n, start=0):
    out = []
    for j in range(n):
        start += int(j in marks)
        out.append(start)
    return tuple(out)


def loss(f, g):
    return sum(abs(a-b) for a, b in zip(f, g, strict=True))


def project():
    # Two margin cells on each side. One position is erased.
    n = 10
    groups = [(2, 3, 4), (6, 7)]
    unit = 2
    options = []
    for counts in product((0, 2), repeat=2):
        pos = {i for G, d in zip(groups, counts, strict=True) for i in G[:d]}
        for offset in range(4):
            options.append((cumulative(pos, n, offset), offset, counts))

    trials = changed = 0
    for support in product((0, 1), repeat=6):
        true = {i+2 for i, x in enumerate(support) if x}
        target = tuple(unit*(len(true.intersection(G))//unit) for G in groups)
        for start in range(4):
            T = cumulative(true, n, start)
            P = next(f for f, v, c in options if v == start and c == target)
            for site in range(-2, n):
                for error in (-4, 0, 3):
                    # One spike or a common shift of the first or last margin.
                    A = tuple(t + error * (i == site or
                                           site == -2 and i < 2 or
                                           site == -1 and i >= n-2)
                              for i, t in enumerate(T))
                    fit, v, _ = min(options, key=lambda o: loss(A, o[0]))
                    L = loss(T, fit)
                    assert L <= 2*loss(A, T)+loss(P, T)
                    z = v-start
                    q = fit[-1]-T[-1]-z
                    assert 2*(abs(z)+abs(z+q)) <= L
                    assert 2*abs(q) <= L
                    assert sum(abs(f-t-z) for f, t in zip(fit, T, strict=True)) <= L+n*abs(z)
                    changed += int(v != start)
                    trials += 1
    # Omitting the right margin loses any test of a last-position increment
    # when a horizon ends immediately before it.
    assert cumulative((7,), 7) == cumulative((), 7)
    assert cumulative((7,), 10) != cumulative((), 10)
    assert changed
    print("band fits, changed offsets", trials, changed)


def geometry():
    # Use the actual growing syntax with many distinct padded waiters.
    # Each test population occupies one specified term in each literal bin.
    def jump(A, n, a, w):
        return size(A + (((((1 << n)-1) << (n+1)) | w)+1)*(1 << a)-1)

    tables = aliases()
    checks = points = 0
    for n, a in ((2, 8), (5, 8), (7, 9)):
        for depth in (4, 11, 21):
            groups = defaultdict(list)
            for e in tables:
                groups[len(e), e[:depth]].append(e)
            for (k, _), group in groups.items():
                ell = 2*k+2*n+a+2
                J = 1 << ell
                D = 1 << (ell-2*k-1)
                assert (k+1)*(1 << a) > ell
                width = D << (k-depth)
                t = min(group)
                start = int("1"+"1"*k+"0"+t[:depth], 2)*width
                end = start + width
                assert width == J >> (k+depth+1)
                actual = []
                for e in group:
                    A = int("1"+"1"*k+"0"+e, 2)*D
                    x, y, Q, _ = intervals(e, ell)
                    assert start <= A and A+2*D <= end
                    assert y+Q <= size(end-D//2)
                    events = [jump(A, n, a, w) for w in range(1 << n)]
                    assert x+Q <= events[0] <= events[-1] < y
                    actual.extend(events)
                assert len(actual) <= D//2
                moved = [size(end-D//2+i) for i in range(len(actual))]
                price = sum(moved)-sum(actual)
                assert 0 <= price <= len(actual)*(size(end)-size(start))
                assert price <= len(actual)*100*J*width
                for X in (size(start), size(end), moved[0]+1, (moved[-1]+actual[0])//2):
                    truncated = sum(max(0, X-j) for j in actual)-sum(max(0, X-j) for j in moved)
                    assert 0 <= truncated <= price
                    checks += 1
                points += len(moved)
    print("group cuts, displaced jumps", checks, points)


def cutoff():
    # alpha=3/4, b=1. First possible exponent of the slower waiter.
    def floor_power(m):
        return isqrt(isqrt(m**3))

    count = 0
    for m in range(20, 241):
        v = floor_power(m)
        for n in (1 << (m-1), (1 << m)-1):
            for a in (m+3*v, m+4*v, 1 << m):
                for k in (40, v, 30*v-1, 80*v):
                    ell = 2*k+2*n+a+2
                    j = ell.bit_length()-1
                    q = floor_power(j)
                    assert k >= 30*q or a-j >= 2*q
                    assert (k+1)*(1 << min(a, j+2)) > ell
                    count += 1
    print("slow waiting positions", count)


def squares():
    checked = 0
    for c in (1, 3, 11):
        running = 0
        events = {2*c*(i+1)**2 for i in range(256)}
        for x in range(65537):
            running += x in events
            assert isqrt(x//(2*c)) == running
            checked += 1
    print("square prefixes", checked)


if __name__ == "__main__":
    project()
    geometry()
    cutoff()
    squares()
