"""Exact epigraph, anchor, and obligatory payment tests."""
from fractions import Fraction as F
from itertools import combinations, product

corners = comparisons = ties = samples = 0
for m in range(1, 6):
    pts = [tuple((j*7+i*3+i*j) % 11 - 5 for j in range(m+1)) for i in range(8)]
    def score(p, v):
        return -p[0]+sum(x*y for x, y in zip(p[1:], v))
    def support(v):
        return max(score(p, v) for p in pts)
    L = max(abs(k) for p in pts for k in p[1:])
    M = L+1
    grid = list(product((0, F(1, 2), 1), repeat=m))
    for a in product((0, 1), repeat=m):
        f = support(a)
        for v in grid:
            e = sum(abs(x-y) for x, y in zip(a, v))
            diff = sum(x-(2*x-1)*y for x, y in zip(a, v))
            assert e == diff and f-support(v) <= L*e
            assert (f >= M*diff+support(v)) == (a == v)
            for p in pts:
                assert (support(v)+M*diff-score(p, a) == 0) == (a == v and score(p, a) == f)
            comparisons += 1
        corners += 1

for d in range(2, 8):
    pairs = list(combinations(range(d), 2))
    def display(a):
        return [a >> i & 1 for i in range(d)] + [
            (a >> i & 1)*(a >> j & 1) for i, j in pairs]
    n = 1 << d
    price = [display(a) for a in range(n)]
    for c in range(1, n):
        t = price[c]
        for x in range(1, n):
            if (c & x).bit_count() != 1:
                continue
            b = price[x][:d]+[-2*k for k in price[x][d:]]
            ds = [ci*bi for ci, bi in zip(t, b)]
            assert sum(ds) == 1
            assert all((1-ci)*s == ci*(s-bi) == 0 for ci, s, bi in zip(t, ds, b))
            ties += 1
            for a in range(n):
                if a & x:
                    continue
                z = price[a]
                pay = [(1-ai)*s for ai, s in zip(z, ds)]
                alt = [ai*(s-bi) for ai, s, bi in zip(z, ds, b)]
                assert pay == price[c & x] and not any(alt)
                samples += 1

groups = 0
for d in range(1, 11):
    for x in range(1, 1 << d):
        m = x.bit_count()
        count = 2**(d-m)
        for s in range(1, d+1):
            for cap in (1, 2, 3):
                # Equal numbers of contacts per possible pivot.
                need = max(0, m-cap*s)*count
                t = 2**(d//8)
                assert (need < t) == (m <= cap*s+(t-1)//count)
                groups += 1
print("corners", corners, "grid", comparisons, "hits", ties,
      "payments", samples, "deletion bounds", groups)
