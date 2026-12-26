"""Hole-symmetric integer lists at specified degree. No auxiliary variables."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, factorial
from single import (add, by_holes, clean, empty, hit, mask, mixed, occupied,
                    subsets, times, unit)


def transpose(f):
    def flip(p):
        return frozenset((j, i) for i, j in p)
    return Counter({(flip(p), flip(z)): c for (p, z), c in f.items()})


def hits(a, s):
    out = unit.copy()
    for j in s:
        out = times(out, hit(a, {j}))
    return out


@cache
def correction(a, holes):
    # 1 minus the number of |a|-subsets of the occupied holes.
    out = Counter()
    for s in subsets(holes):
        factor = 1-comb(len(s), len(a))
        if not factor:
            continue
        guard = empty(a, holes-s)
        if len(s) < len(a):
            # Include the hits to enforce that s is exact.
            f = times(hits(a, s), by_holes(a, s))
        else:
            f = transpose(occupied(s, a))
        add(out, times(guard, f), factor)
    return clean(out)


def make(n, b):
    hs = frozenset(range(n))
    parts = [frozenset(range(i, min(n, i+b))) for i in range(0, n, b)]
    parts.append(frozenset({n}))
    out = Counter()

    def visit(prefix, prev):
        a = parts[len(prev)]
        add(out, times(prefix, correction(a, hs)))
        for ss in combinations(range(n), len(a)):
            s = frozenset(ss)
            for j, (other, t) in enumerate(prev):
                w = t & s
                if not w:
                    continue
                # Rebuild the prefix without the hits used in D.
                f = mixed(other, a, w)
                f = times(f, hits(a, s-w))
                for k, (o, v) in enumerate(prev):
                    f = times(f, hits(o, v-w if k == j else v))
                add(out, f)
                break
            else:
                assert len(prev)+1 < len(parts)
                visit(times(prefix, hits(a, s)), prev+[(a, s)])

    visit(unit.copy(), [])
    return clean(out)


def verify(n, b):
    f = make(n, b)
    # Compile the full multilinear function including every pair source.
    values = [0] * (1 << (n*(n+1)))
    prices = []
    eligible = 0
    for (p, z), c in f.items():
        assert type(c) is int and c and not p & z
        assert all(0 <= i <= n and 0 <= j < n for i, j in p | z)
        assert (len({i for i, j in p}) < len(p) or
                len({j for i, j in p}) < len(p) or
                any(all((i, j) in z for j in range(n)) for i in range(n+1)))
        for k in range(n-1):
            def swap(a):
                return frozenset((i, 2*k+1-j if k <= j <= k+1 else j)
                                 for i, j in a)
            assert f[swap(p), swap(z)] == c
        prices.append(len(p)+len(z))
        x, y = mask(n, p), mask(n, z)
        u = y
        while u:
            values[x | u] += c*(-1)**u.bit_count()
            u = (u-1) & y
        values[x] += c
        # Completion using all first n rows and the last row empty.
        if (all((n, j) in z for j in range(n)) and
                all(any((i, j) in p | z for i in range(n)) for j in range(n))):
            eligible += 1
    assert values[0] == 1 and values.count(0) == len(values)-1
    degree = max(prices)
    assert 2*n <= degree <= 2*b*n
    assert len(f)*(degree-n)**n >= factorial(n)*n**n
    print(n, b, 'degree/support/mass/peak', degree, len(f),
          sum(map(abs, f.values())), max(map(abs, f.values())),
          'last row empty and other holes covered', eligible)


def partitions(n, k=1):
    if n == 0:
        yield ()
    for i in range(k, n+1):
        for rest in partitions(n-i, i):
            yield (i,)+rest


def costs():
    # Every slice multiplicity vector on n selected rows or n holes.
    count = 0
    for n in range(1, 31):
        for v in partitions(n):
            count += 1
            q = sum(t*t for t in v)
            mult = 1
            for t in v:
                mult *= factorial(t)
            assert n**n*mult <= q**n
    print('integer partitions checked', count)


if __name__ == "__main__":
    costs()
    for n in range(1, 5):
        for b in range(1, n+1):
            verify(n, b)
