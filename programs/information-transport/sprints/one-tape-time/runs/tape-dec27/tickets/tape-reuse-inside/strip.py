"""Finite tests on the prefix rows, independent of machine paths."""
from itertools import combinations
from math import gcd, isqrt


def maps(k, i):
    a, c = divmod(i, k)
    return (i, *((a+2*c+j) % k*k+c for j in (0, 1)),
            *(a*k+(c+2*a+j) % k for j in (0, 1)))


def induced(k, r):
    return [(i, j) for i in range(k*r) for j in maps(k, i)[1:] if j < k*r]


def bisections():
    total = 0
    minima = []
    for k, r in ((3, 3), (4, 4), (5, 3), (6, 3), (8, 2), (9, 2)):
        n = k*r
        masks = [(1 << i, 1 << j) for i, j in induced(k, r) if i != j]
        best = len(masks)
        for subset in combinations(range(n), n//2):
            mask = sum(1 << i for i in subset)
            best = min(best, sum(bool(mask & i) != bool(mask & j) for i, j in masks))
            total += 1
        assert best > 0
        minima.append((k, r, best))
    print("bisections, minima by (k, rows, cut)", total, minima)


def route():
    count = skipped = tested = 0
    for k in range(4, 128):
        for r in sorted({k, (k+1)//2, (k+3)//4, (k+7)//8}):
            m = 2*((k+r-1)//r)
            step = gcd(2, k)
            expected = step*sum(len(range(j, r, step))**2 for j in range(step))
            overlap = sum((a+2*c) % k < r for a in range(r) for c in range(k))
            assert overlap == expected >= r*r
            count += 1
            for a in range(r-1):
                # Use all nonzero short rotations, even very small ones.
                choices = [((4*a*h+k//2) % k-k//2, h) for h in range(1, m+1)]
                w, h = min(choices, key=lambda pair: abs(pair[0]))
                assert abs(w)*m <= k
                if w == 0:
                    skipped += 1
                    continue
                for c in range(k):
                    # Move a-2c towards zero in steps of -w.
                    t = ((a-2*c) % k)//w if w > 0 else (-((2*c-a) % k//w))
                    assert 0 <= t <= (k+abs(w)-1)//abs(w)
                    j = t*h
                    z = (c+2*j*a) % k
                    assert (c+2*j*(a+1)-2*j) % k == z
                    source = (a-2*z) % k
                    assert source < r
                    assert maps(k, source*k+z)[1:3] == (a*k+z, (a+1)*k+z)
                    tested += 1
    print("overlaps, resonant rows skipped, routes", count, skipped, tested)


def traps():
    # Ordered pairs in the induced graph. Add the two families of unit
    # edges to get all source pairs sharing a selected target.
    for k in (64, 128, 256, 512):
        r, s = k//4, isqrt(k)
        lo, hi = 7*k//32, 9*k//32
        a = {i*k+c for i in range(s) for c in range(lo, hi)}
        cut = vertical = 0
        for i in range(k*r):
            for e, j in enumerate(maps(k, i)[1:]):
                if j < k*r and ((i in a) != (j in a)):
                    cut += 1
                    vertical += e < 2
        assert vertical == 0
        # Unit row and column edges contribute |I| + 2s.
        all_pairs = cut + (hi-lo) + 2*s
        assert all_pairs <= 4*s*s + k + 2*s
        print("side, set size, induced cut, all-pair cut", k, len(a), cut, all_pairs)


if __name__ == "__main__":
    bisections()
    route()
    traps()
