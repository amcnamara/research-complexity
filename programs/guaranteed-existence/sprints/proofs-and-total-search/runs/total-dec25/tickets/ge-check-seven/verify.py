"""Rank recurrence and exact labeled tests for the pinned first ordering proof.
Standard library, with no dependence on the parent's tables or implementation.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial as fac, perm, prod


def gaps(m, t):
    for ranks in combinations(range(m), t):
        yield tuple(b-a-1 for a, b in zip((-1,)+ranks, ranks+(m,)))


def merge(a, i):
    return a[:i-1] + (a[i-1]+a[i]+1,) + a[i+1:]


def tables(m, depth):
    """Recover every coefficient by looking up at most two parents per short part."""
    old = {(m,): Q(1)}
    ordinary = [{(m,): 1}]
    for t in range(1, depth+1):
        size = m >> t
        new, raw = {}, {}
        overlaps = 0
        for a in gaps(m, t):
            options = []
            for i in range(1, t+1):
                if a[i] < size:
                    left = old[merge(a, i)]
                    right = old[merge(a, i+1)] if i < t else 0
                    options.append((left-right)/(a[i]+1))
            overlaps += len(options) > 1
            assert len(set(options)) <= 1
            r = new[a] = options[0] if options else Q(0)
            assert abs(r) <= 2**t and (not r or a[0] >= size)
            if r:
                q = r*fac(m)/prod(map(fac, a))
                assert q.denominator == 1
                raw[a] = int(q)
        # Substitute the successive differences from left to right.
        for i in range(1, t+1):
            dest = defaultdict(int)
            for a, c in raw.items():
                if c:
                    for h in range(a[i]+1):
                        key = a[:i-1]+(a[i-1]+h, a[i]-h)+a[i+1:]
                        dest[key] += (-1)**h*comb(a[i], h)*c
            raw = dest
        w = {g: c for g, c in raw.items() if c}
        assert sum(w.values()) == comb(m, t)
        assert all(g[0] >= size for g in w)
        # Newton basis on the actual inserted rank, including empty gaps.
        tests = 0
        for g in gaps(m, t-1):
            for i in range(t):
                base = i + sum(g[:i])
                pairs = [(base+a, w.get(g[:i]+(a, g[i]-1-a)+g[i+1:], 0)
                          - ordinary[-1].get(g, 0)) for a in range(g[i])]
                for j in range(size):
                    assert sum(c*comb(x, j) for x, c in pairs) == 0
                    tests += 1
        print('gap law', m, t, 'overlaps', overlaps, 'moments', tests,
              'max |r|', max(map(abs, new.values())), 'nonzero', len(w))
        ordinary.append(w)
        old = new
    return ordinary


def induced(m, w, needed):
    """Probability of one relative order on r labels, the specified t among them.
    needed records how many of the r-t other labels fit in each gap.
    """
    r = sum(needed)+len(needed)-1
    num = sum(c*prod(comb(a, b) for a, b in zip(g, needed, strict=True))
              for g, c in w.items())
    return Q(num, perm(m, r))


def ranks():
    small = tables(8, 3)
    for depth in (1, 2, 4):
        tables(2**depth, depth)
    # Same observation, with all three labels of one group beating the other two.
    def shared(m, laws):
        return (12*induced(m, laws[3], (0, 0, 0, 2)),
                12*induced(m, laws[2], (3, 0, 0)))
    short = shared(8, small)
    print('insufficient moment depth', short)
    assert short == (Q(-1, 2), Q(1, 2))
    # k=2, R=2, K=3, d=6 in the proof.
    m = 64
    laws = tables(m, 3)
    assert shared(m, laws) == (Q(1, 10),)*2
    for t, law in enumerate(laws):
        for need in gaps(6, t):
            assert induced(m, law, need) == Q(1, fac(6))
    # Fix a center, specify all but h of its wins and leave h comparisons free.
    def almost(h):
        return fac(m-1-h)*induced(m, laws[1], (0, m-1-h))
    assert all(almost(h) == 0 for h in range(32))
    assert almost(32) == Q(1, 32)
    sink = fac(m-1)*induced(m, laws[1], (m-1, 0))
    assert sink == Q(1-comb(m-1, 32), m)
    print('64-label star with 32 free edges', almost(32), 'sink', sink)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ranks()
