"""Finite tests of the physical terminals, two cuts and the sign comparison."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def dot(x, y):
    return (x & y).bit_count() & 1


def forms(v0, v1):
    def choose(b):
        return next(i for i in range(8) if (dot(i, v0), dot(i, v1)) == (b, 1))
    return choose(1), choose(0)


def terminals():
    # Enumerate all ordered choices of raw stars at both endpoints.
    choices = list(permutations(range(1, 8), 2))
    count = 0
    for u, v in product(choices, repeat=2):
        a, b = forms(*u)
        c, e = forms(*v)
        for x, y, t in product(range(2), repeat=3):
            out = [(dot(b, left), dot(e, right))
                   for left, right in product((0, u[x]), (0, v[y]))
                   if dot(a, left) == t and dot(b, left) == dot(c, right)]
            assert out == [(t*x, t*x*y)]
            count += 1
    return count


def cells():
    count = 0
    for m in range(1, 18):
        n = 7*m
        for a, t, s in combinations(range(n+3), 3):
            b, c, d = t-a-1, s-t-1, n+2-s
            z = min(a+b, a+c, d+b, d+c)
            assert z == min(a, d) + min(b, c)
            if 3*z >= n:
                low = max(min(a, d), min(b, c))
                assert 6*low >= n
                assert 36*((low-m+5)//6) >= m
            count += 1
    return count


def rectangle_checks():
    count = skew = 0
    for d in range(1, 4):
        n = 1 << d
        sides = [[x for x in range(n) if mask >> x & 1] for mask in range(1 << n)]
        for u, v in product(sides, repeat=2):
            area = len(u)*len(v)
            odd = sum(dot(x, y) for x in u for y in v)
            assert (area - 2*odd)**2 <= n*area
            # One unexposed exterior path. Both exterior parities count.
            for p, q in [(area-odd, odd), (odd, area-odd)]:
                # Negative density less than one half of positive density.
                if 2*q*(2*n+1) < p*(2*n-1):
                    assert 2*q < p and area < 16*n
                    skew += 1
                count += 1
    return count, skew


def two_cuts():
    # Two opposite orientations. Each sends a bit and receives an actual
    # reply. Neither orientation sees the far raw string.
    def trace(x, y, a, b):
        first = a >> x & 1
        back = b >> (2*y + first) & 1
        hit = (x & 1) == back
        return first, back, hit

    records = hits = 0
    for a, b in product(range(16), range(256)):
        table = defaultdict(set)
        for x, y in product(range(4), repeat=2):
            f, r, h = trace(x, y, a, b)
            g, s, k = trace(y, x, (7*a+1) % 16, (43*b+7) % 256)
            if h and k:
                table[f, r, g, s].add((x, y))
        # A string and the receiver tuple uniquely recover the joint record.
        left, right = {}, {}
        for key, pairs in table.items():
            f, r, g, s = key
            u = {x for x, _ in pairs}
            v = {y for _, y in pairs}
            assert pairs == set(product(u, v))
            for x in u:
                assert left.setdefault((x, r, g), key) == key
            for y in v:
                assert right.setdefault((y, f, s), key) == key
            hits += len(pairs)
            records += 1
    return records, hits


def scores():
    # Send x, return its inner product with y. On even hits the receiver of
    # x predicts uniformly from its row of possible partners. Use exact masses.
    checks = 0
    for d in range(1, 11):
        n = 1 << d
        counts = Counter(y for x, y in product(range(n), repeat=2) if not dot(x, y))
        assert counts[0] == n and all(k == n//2 for y, k in counts.items() if y)
        assert sum(counts.values()) == n*(n+1)//2
        for t in range(d+1):
            short = sum(k for k in counts.values() if k <= 1 << t)
            # Area <= n here, so Cauchy gives the sharper factor 1.
            assert short**2 <= n**3 * (1 << t)
            checks += 1
    return checks


def adverse():
    # Four transmitted rails from two equality checks.
    def fold(word, mask):
        z, o = 1, 0
        for i in range(4):
            if mask >> i & 1:
                b = word >> i & 1
                z, o = ((z & (1-b)) | (o & b)), ((o & (1-b)) | (z & b))
        assert o == dot(word, mask) and z + o == 1
        return z, o

    rails = {(x, a): fold(x, a) for x, a in product(range(16), repeat=2)}
    tests = 0
    for x, y in product(range(16), repeat=2):
        accept = 0
        for a, b in product(range(16), repeat=2):
            accept += all(any(i & j for i, j in zip(rails[x, c], rails[y, c]))
                          for c in (a, b))
            tests += 1
        assert accept == (256 if x == y else 64)
    # Positive implementation of complements on each slice and rare masks.
    slices = 0
    for word in range(256):
        w = word.bit_count()
        for i in range(8):
            assert ((word & ~(1 << i)).bit_count() >= w) == (not (word >> i & 1))
            slices += 1
    rare = 0
    for j in range(1, 9):
        for sign in (0, 1):
            hits = 0
            for coins in range(256):
                trigger = (coins % (1 << j) == 0)
                b = coins & 1
                for disabled in (0, 1):
                    c = sign if trigger else disabled
                    a = b | (trigger & c)
                    assert b <= a
                    hits += a-b
                    rare += 1
            assert hits == sign * (512 >> j)
    return tests, slices, rare


def median():
    # Include ties at the median and strictly one-sided unsuccessful trials.
    def visit(left, right):
        m = sorted(left)[len(left)//2]
        retry = []
        resolved = 0
        for i, j in product((-1, 0, 1), repeat=2):
            u = [x for x in left if (x > m) - (x < m) == i]
            v = [y for y in right if (y > m) - (y < m) == j]
            if i == j != 0:
                if u and v:
                    retry.append((u, v))
            else:
                assert all((x >= y) == (i >= j) for x in u for y in v)
                resolved += len(u)*len(v)
        assert 2*resolved >= len(left)*len(right)
        return resolved + sum(visit(u, v) for u, v in retry)

    cases = 0
    for left in product(range(4), repeat=4):
        for right in product(range(4), repeat=3):
            assert visit(left, right) == 12
            cases += 1
    return cases


if __name__ == "__main__":
    print("median tests", median())
    print("terminal settings", terminals())
    print("cell counts", cells())
    print("signed rectangles, skew", *rectangle_checks())
    print("two-cut records, hits", *two_cuts())
    print("length cutoffs", scores())
    print("equality tests, complement rails, rare masks", *adverse())
