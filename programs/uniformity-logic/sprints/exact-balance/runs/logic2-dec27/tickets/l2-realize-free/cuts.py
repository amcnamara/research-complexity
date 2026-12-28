"""Finite adverse tests for the marginal proof. No search for feasible laws."""
from fractions import Fraction
from itertools import product


def rows(width, height):
    """Erase all steps with bad sources in a wrapped rectangular frame."""
    roots = set(product(range(width), range(height)))
    first = {(0, t) for t in range(height)}
    bottom = {(i, 0) for i in range(width)}
    a = len(first & bottom)

    def h(x):
        return ((x[0] + 1) % width, x[1])

    def v(x):
        return (x[0], (x[1] + 1) % height)

    total = b0_hits = b1_hits = deep = 0
    for mask in range(1 << len(roots)):
        bad = {x for i, x in enumerate(sorted(roots)) if mask >> i & 1}
        good = roots - bad
        inv = {v(x): x for x in good}
        prev = {h(x): x for x in good}
        nv, nh = roots - inv.keys(), roots - prev.keys()
        assert len(nv) == len(nh) == len(bad)
        for t in range(height):
            tied = {x for x in roots if x[1] == t}
            hf = {x for x in first & bad if x[1] < t}
            ng = {x for x in first & nv if x[1] <= t and x not in bottom}
            assert len(tied & first) == a - len(hf) + len(ng)
            for length in range(1, height - t):
                broken = {}
                for z in tied:
                    y = z
                    for i in range(length + 1):
                        if y in bad:
                            broken[z] = y
                            break
                        y = v(y)
                intact = tied - broken.keys()
                if not intact:
                    continue
                starts = {z for z in intact if z in first or prev.get(z) not in intact}
                b0 = (starts - first) & nh
                b1 = starts - first - b0
                charged = {z: broken[prev[z]] for z in b1}
                recovered = {}
                for fail in bad:
                    i = fail[1] - t
                    if not 1 <= i <= length:
                        continue
                    u = fail
                    for _ in range(i):
                        u = inv.get(u)
                    if u is not None and h(u) in b1:
                        recovered[fail] = h(u)
                assert len(set(charged.values())) == len(charged)
                assert {y: z for z, y in charged.items()} == recovered
                # Use two failed slots per bad root for the minimum payment.
                d = a + 4 * len(bad)
                j = (len(bad) + len(hf) + len(nv - ng)
                     + len(first & broken.keys()) + len(nh - b0)
                     + len(bad - recovered.keys()))
                assert j == d - len(starts) and j >= 0
                total += 1
                b0_hits += bool(b0)
                b1_hits += bool(b1)
                deep += any(x[1] - t > 1 for x in recovered)
    assert b0_hits and b1_hits and deep
    return total, b0_hits, b1_hits, deep


def arc(m, t):
    """Distances are backwards from p=0. Exclude the left endpoint."""
    return frozenset((-j) % m for j in range(t))


def cuts():
    intervals = cases = 0
    for m in range(96, 130):
        def band(a, b, d):
            return [arc(m, t) for t in range((a * m + d - 1) // d, b * m // d + 1)]
        small, mid, large = band(1, 2, 8), band(2, 3, 6), band(5, 6, 8)
        assert all(len(group) * 16 >= m for group in (small, mid, large))
        assert all(i < j for i in small for j in mid)
        assert all(i < j for i in mid for j in large)
        for start in range(m):
            for length in range(1, 7):
                c = {(start + i) % m for i in range(length)}
                end = (start + length) % m
                intervals += 1
                for window in mid:
                    r = (-len(window)) % m
                    assert (0 in c) - (r in c) == (start in window) - (end in window)
                    if start not in window:
                        assert all(start not in sub for sub in small)
                    if end in window:
                        assert all(end in sup for sup in large)
                    cases += 1
    return intervals, cases


def defects():
    count = 0
    for n in range(6, 101):
        for k in range(2, n // 3 + 1):
            p2 = Fraction(k * (k - 1), 4 * n * (n - 1))
            p1 = Fraction(3 * k, 2 * n) - 2 * p2
            p0 = 1 - p1 - p2
            assert min(p2, p1, p0) >= 0
            mean = n * (2 * p2 + p1) / k
            pairs = n * (n - 1) * 2 * p2 / (k * (k - 1))
            assert pairs - mean + 1 == 0 and pairs == Fraction(1, 2)
            assert pairs + mean - mean**2 == Fraction(-1, 4)
            count += 1
    return count


if __name__ == "__main__":
    for dims in [(3, 3), (3, 4), (4, 3)]:
        print("frame", dims, "cases, missing, broken, deep", rows(*dims))
    print("intervals, arcs", cuts())
    print("abstract laws", defects())
