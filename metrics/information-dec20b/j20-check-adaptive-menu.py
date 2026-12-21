"""Exact finite controls on second-cap rows. No asymptotic inference from samples."""
from fractions import Fraction as F
from math import comb


def rows(d, parity):
    # One negative t. All other rows are strictly in the two-cap region.
    s = F(3, 5)
    out = []
    for j in range(parity, d + 2, 2):
        t = F(2 * j - 1, 200 * (d + 1))
        p = (1-s, (s+t)/2, (s-t)/3, (s-t)/6)
        assert sum(p) == 1 and min(p) >= F(9, 100)
        out.extend([p]*comb(d+1, j))
    assert len(out) == 2**d
    return out


def means(points, w):
    return [sum(x*y for x, y in zip(p, w)) for p in points]


def law(q):
    a = [F(1)]
    for p in q:
        a = [(1-p)*x + p*y for x, y in zip(a+[0], [0]+a)]
    return a


def tv(a, b):
    return sum(abs(x-y) for x, y in zip(a, b))/2


def check(d):
    left, right = (rows(d, i) for i in (0, 1))
    h = F(1, 10**16)
    settings = [(0, 1, 0, 0), (h, 0, h, 0), (1, 1-h, 1, 1),
                (1, 0, 0, 0), (h,)*4, (1,)*4, (0,)*4]
    pairs = []
    for j, w in enumerate(settings):
        a, b = (means(x, w) for x in (left, right))
        for k in range(d+1):
            assert sum(x**k for x in a) == sum(x**k for x in b)
        assert (sum(x**(d+1) for x in a) != sum(x**(d+1) for x in b)) == (j < 3)
        p, q = law(a), law(b)
        assert (p != q) == (j < 3)
        pairs.append((p, q))
    p, q = pairs[0]
    risks = [tv(x, y) for x, y in pairs]
    assert 0 < risks[1] < risks[0] and 0 < risks[2] < risks[0]
    # Repeat at the first setting or branch based on the first count.
    # Common count mass gives an upper bound even at impossible histories.
    actual = F(0)
    bound = risks[0]
    for k, (a, b) in enumerate(zip(p, q)):
        j = k % len(pairs)
        x, y = pairs[j]
        actual += tv([a*z for z in x], [b*z for z in y])
        bound += min(a, b)*risks[j]
    assert risks[0] <= actual <= bound <= 2*max(risks)
    print(d, len(p)-1, float(risks[0]), float(actual))


if __name__ == "__main__":
    print("degree, row count, one record TV, adaptive two record TV")
    for degree in range(1, 6):
        check(degree)
