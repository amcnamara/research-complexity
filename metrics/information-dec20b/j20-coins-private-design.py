"""Exact controls for restricted binary designs. Python 3.13, no dependencies."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def basis(rows):
    perpendicular = []
    for row in rows:
        v = tuple(map(F, row))
        for w in perpendicular:
            c = dot(w, v)/dot(w, w)
            v = tuple(x-c*y for x, y in zip(v, w))
        if any(v):
            perpendicular.append(v)
    return perpendicular


def projected_designs():
    # Three kernels, including linearly dependent and repeated rows. The
    # augmented projection must preserve numerator and denominator separately.
    ones = (1,)*5
    channels = [(1, 1, 0, 0, 0), (0, 0, 1, 1, 1), (0, 2, 3, -1, -3),
                (1, 0, 0, 0, 0), (1, -1, 1, -1, 1), (0,)*5]
    designs = leaves = 0
    for menu in product(channels, repeat=3):
        # Randomized signs with probability of one 1/2 + row[i]/18.
        rows = [ones] + [tuple(F(9+x, 18) for x in row) for row in menu]
        q = basis(rows)
        trace = 0
        for j in range(5):
            h = tuple(sum(w[j]*w[i]/dot(w, w) for w in q) for i in range(5))
            assert dot(h, h) == h[j]
            trace += h[j]
            assert all(dot(row, h) == row[j] for row in rows)
            # Shift along h may leave the positive orthant. Evaluating
            # the projected means still defines the same experiment.
            raw = tuple(F(i+1, 1000) for i in range(5))
            v = tuple(x + (i == j) for i, x in enumerate(raw))
            z = tuple(x+y for x, y in zip(raw, h))
            assert sum(z) == sum(v)
            def law(w):
                p = [dot(row, w)/sum(w) for row in rows[1:]]
                assert all(F(1, 3) <= x <= F(2, 3) for x in p)
                return [prod((x if bit else 1-x) for t, bit in enumerate(bits)
                             for x in [p[sum(bits[:t]) % 3]])
                        for bits in product((0, 1), repeat=3)]
            a, b = law(v), law(z)
            assert a == b and sum(a) == 1
            leaves += len(a)
        assert trace == len(q)
        designs += 1
    # Omitting ones fails for a single nonconstant kernel.
    row = (F(1, 3), F(2, 3))
    assert dot(row, (1, 2)) == dot(row, (3, 1))
    assert F(1, 3) != F(1, 4)
    return designs, leaves


def smoothing():
    def integral(coeffs):
        return sum(F(a, i+1) for i, a in enumerate(coeffs))

    f = [0, 0, 30, -60, 30]
    df = [(i+1)*x for i, x in enumerate(f[1:])]
    assert integral(f) == 1 and integral(df) == 0
    assert integral([120, -480, 480]) == 40
    tests = 0
    for v in product(range(-2, 3), repeat=4):
        # Include all mixed products in the directional information.
        actual = sum(x*y*(40 if i == j else integral(df)**2)
                     for i, x in enumerate(v) for j, y in enumerate(v))
        assert actual == 40*dot(v, v)
        tests += 1
    # Distinct first two moments would prevent cubic cancellation.
    signed = (-1, 3, -3, 1)
    assert [sum(w*x**h for x, w in enumerate(signed)) for h in range(4)] == [0, 0, 0, 6]
    return tests


def subset_oracle():
    cases = 0
    k = 6
    for raw in [(0, 0, 0, 0, 0, 1), (1, 1, 1, 1, 1, 1), (1, 3, 0, 4, 8, 1)]:
        p = [F(x, sum(raw)) for x in raw]
        target = sum(min(k*x, 1) for x in p)/k
        for d in (1, 2, 4):
            overlaps = []
            for subset in combinations(range(k), d):
                overlaps.append(sum(min(k*p[i], 1) for i in subset)/F(d))
                def sign(j, t):
                    return (-1)**((j & t).bit_count())
                law = []
                for t in range(d):
                    mean = sum(sign(j, t)*p[i] for j, i in enumerate(subset))/3
                    for bit in (-1, 1):
                        law.append(((1+bit*mean)/(2*d),
                                    [3*bit*sign(j, t) for j in range(d)]))
                assert sum(w for w, _ in law) == 1
                for j, i in enumerate(subset):
                    assert sum(w*y[j] for w, y in law) == p[i]
                    for l in range(d):
                        assert sum(w*y[j]*y[l] for w, y in law) == 9*(j == l)
                        cases += 1
            assert sum(overlaps)/len(overlaps) == target
            assert sum((u-target)**2 for u in overlaps)/len(overlaps) <= F(1, 4*d)
    return cases


if __name__ == "__main__":
    print("menus and adaptive leaves", projected_designs())
    print("score norms", smoothing())
    print("subset second moments", subset_oracle())
