"""Exhaust the inputs and point-test selections in layer-control.md."""
from itertools import combinations
from math import comb


def subsets(m, k):
    return [sum(1 << j for j in s) for s in combinations(range(m), k)]


def check(k):
    m = 2*k
    z = 1 << (m-1)
    full = (1 << m)-1
    side = subsets(m, k)
    witnesses = []
    for w in subsets(m-1, k):
        i = w & -w
        j = (w-i) & (i-w)
        witnesses.append((w-i+z, w-j+z))

    def accepts(p, q):
        return p != q and bool((p | q) & z)

    assert all(accepts(p, q) for p, q in witnesses)
    for p in side:
        good = full ^ p if p & z else z
        for q in side:
            assert accepts(p, q) == accepts(q, p) == bool(good & q)

    # The existential query is the upward closure of the accepted pairs.
    cube = bytearray(1 << (2*m))
    for p in side:
        for q in side:
            if accepts(p, q):
                cube[p | (q << m)] = 1
    for bit in range(2*m):
        t = 1 << bit
        for x in range(len(cube)):
            if x & t:
                cube[x] |= cube[x ^ t]
    for word, truth in enumerate(cube):
        x, y = word & full, word >> m
        assert truth == bool(min(x.bit_count(), y.bit_count()) >= k and
                             (x | y) & z and (x | y).bit_count() > k)
    # A rejecting union either omits z on both sides, or is a diagonal.
    # For each selected set take the lowest permitted cutoff for each gap.
    maxima = [0, 0, 0]
    diag = [p | (p << m) for p in side]
    big = (z-1) | ((z-1) << m)
    candidates = [x | (y << m) for x, y in witnesses]
    for sel in range(len(cube)):
        b = max((sel & big).bit_count(), max((sel & d).bit_count() for d in diag))
        count = [0, 0, 0]
        for point in candidates:
            pat = point & sel
            union = (pat & full) | (pat >> m)
            if union.bit_count() <= k or not union & z:
                continue
            assert union.bit_count() == k+1
            gap = b - pat.bit_count()
            for c in range(max(0, gap), 3):
                count[c] += 1
        for c, n in enumerate(count):
            assert n <= comb(k+c+2, k)
            maxima[c] = max(maxima[c], n)
    # Anchored projections must keep every member of each right witness.
    for i in range(m):
        with_i = [p for p in side if p & (1 << i)]
        for q in side:
            if not all(accepts(p, q) for p in with_i):
                continue
            assert not q & (1 << i)
            for bit in range(m):
                if q & (1 << bit):
                    p = q ^ (1 << bit) ^ (1 << i)
                    assert p in with_i
                    # The proper projection omitting bit can be activated
                    # on the rejecting diagonal p,p.
                    assert not (q & ~(1 << bit)) & ~p
    print(k, len(cube), len(witnesses), maxima)


if __name__ == "__main__":
    for size in range(2, 5):
        check(size)
