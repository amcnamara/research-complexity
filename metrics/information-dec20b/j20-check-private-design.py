"""Exact leverage, denominator and subset checks for the binary design."""
from fractions import Fraction as F
from itertools import combinations, product
from math import atan, pi


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def leverage(n):
    # Isolate a singleton, then a mean and a linear direction on the bulk.
    k = n+1
    slope = [0] + [2*j-n+1 for j in range(n)]
    rows = [[F(1, 2)+F(int(i == 0), 8) for i in range(k)],
            [F(1, 2)+F(x, 8*n) for x in slope]]
    assert all(min(row) >= F(1, 3) and max(row) <= F(2, 3) for row in rows)
    trace, negatives = F(0), 0
    for i in range(k):
        v = [F(int(i == 0))] + [F(int(i != 0), n)+F(slope[i]*x, dot(slope, slope))
                                for x in slope[1:]]
        a = dot(v, v)
        assert sum(v) == 1 and a == v[i]
        assert (a == 1 if i == 0 else a <= F(4, n))
        trace += a
        for row in rows:
            assert dot(row, v) == row[i]
        h = [F(1, 1000)] * k
        shifted = [x+8*y for x, y in zip(h, v)]
        raw = [x+8*int(i == j) for j, x in enumerate(h)]
        negatives += min(shifted) < 0
        for row in rows:
            assert dot(row, shifted)/sum(shifted) == dot(row, raw)/sum(raw)
        for t in (F(1, 8), F(1, 3), F(1, 2)):
            if a <= t*t:
                assert a**3 <= (t*a)**2
            else:
                assert t**4 <= t*t*a
    assert trace == 3 and negatives > 0
    return negatives


def subset(k, d):
    count = 0
    for p in ([F(1)]+[F(0)]*(k-1), [F(1,k)]*k,
              [F(2*j, k*(k-1)) for j in range(k)]):
        vals = []
        for selected in combinations(range(k), d):
            vals.append(sum(min(F(1), k*p[j]) for j in selected)/d)
            ys = [[(-1)**((i & j).bit_count()) for j in range(d)] for i in range(d)]
            means = [sum(p[j]*v for j, v in zip(selected, row)) for row in ys]
            for i, j in product(range(d), repeat=2):
                assert sum(row[i]*mean for row, mean in zip(ys, means))/d == p[selected[i]]
                assert sum(row[i]*row[j] for row in ys) == d * (i == j)
                count += 1
        expected = sum(min(F(1,k), x) for x in p)
        assert sum(vals)/len(vals) == expected
        assert sum((x-expected)**2 for x in vals)/len(vals) <= F(1,4*d)
    return count


print("negative surrogate columns:", sum(leverage(n) for n in [4, 9, 32, 97]))
print("subset pairs:", sum(subset(k,d) for k,d in [(8,8), (9,4), (13,2)]))
for ratio in (.02/.05, .07/.2):
    assert 2*atan(ratio)/pi + .02 < 1/3
print("Cauchy budget checks passed")
