"""Exhaustive local checks for envelope.md. Only the last test fixes a function."""
from itertools import combinations
from functools import lru_cache


def tent(u, v):
    return max(0, u-2*max(0, u-v))


def clip(m, r, q, u, bit):
    return q+u > m+r or (q+u >= m and bit)


def check_local():
    cells = steps = converse = 0
    for m in range(1, 17):
        for r in range(1, m+1):
            for s in range(r):
                for t in range(m+1):
                    u = m-t
                    values = [tent(u, v) for v in range(m+r+1)]
                    assert values[u] == u
                    assert all(b-a in (0, 1, 2) for a, b in zip(values, values[1:]))
                    for w in range(m+1):
                        v = m+r-w
                        assert (w + values[v] > m+s) == (s < w-t < 2*r-s)
                        cells += 1
    # Every unary map at small lengths. A possible positive and negative
    # address vector on a single word are checked separately.
    for m in range(1, 6):
        for r in range(1, min(3, m)+1):
            for s in range(r):
                def extend(a):
                    if len(a) == m+r+1:
                        yield a
                    else:
                        for i in range(a[-1], min(m+s, a[-1]+2)+1):
                            yield from extend(a + [i])
                for top in range(m+s+1):
                    for a in extend([top]):
                        for w in range(m+1):
                            if w+a[m+r-w] <= m+s:
                                for t in range(max(0, w-(2*r-s-1)), w-s):
                                    assert a[m-t] < m-t
                                    steps += 1
                for mask in range(1 << (m+1)):
                    a = [max((tent(m-t, v) for t in range(m+1)
                              if mask >> t & 1), default=0) for v in range(m+r+1)]
                    for w in range(m+1):
                        if mask >> w & 1:
                            assert w + a[m-w] >= m
                        blocked = any(mask >> t & 1 for t in range(max(0, w-(2*r-s-1)), w-s))
                        assert (w + a[m+r-w] > m+s) == blocked
                        converse += 1
    print("tent and upper endpoint", cells, "forced", steps, "envelopes", converse)


def check_chains():
    count = 0
    for start in range(1, 14):
        for end in range(start):
            for length in range(start-end):
                for sub in combinations(range(end+1, start), length):
                    seq = (start,) + sub[::-1] + (end,)
                    hits = set()
                    for r, s in zip(seq, seq[1:]):
                        hits.update(range(s+1, 2*r-s))
                    assert hits == set(range(end+1, max(hits)+1))
                    count += 1
    print("chains", count)


def interior():
    m, r, s = 6, 2, 1
    def truth(x):
        return bool(x & 1 or ((x & 2) and (x & 0b111000)))

    def test(x, t):
        if t == 1:
            return bool(x & 1 or x & 6 == 6)
        return truth(x)

    @lru_cache(None)
    def a(x, v):
        return max((tent(m-t, v) for t in range(m+1) if test(x, t)), default=0)

    rows = miss_yes = miss_no = 0
    for x in range(1 << m):
        w = x.bit_count()
        for v in range(m+r+1):
            b = a(x, v)
            if v:
                assert a(x, v-1) <= b <= a(x, v-1)+2
            assert all(b <= a(x | 1 << i, v) for i in range(m))
            child = clip(m, s, w, b, truth(x))
            actual = clip(m, r, w, v, child)
            assert actual == clip(m, r, w, v, truth(x))
            rows += 1
        e = a(x, m-1) >= m-1
        assert e == test(x, 1)
        if w == 1 and truth(x):
            assert e
        if w == 3 and not truth(x):
            assert not e
        if w == 2 and e != truth(x):
            miss_yes += truth(x)
            miss_no += not truth(x)
    assert truth(10) and not test(10, 1)
    assert not truth(6) and test(6, 1)
    print("clipped rows", rows, "interior missed yes", miss_yes, "accepted no", miss_no)


if __name__ == "__main__":
    check_local()
    check_chains()
    interior()
