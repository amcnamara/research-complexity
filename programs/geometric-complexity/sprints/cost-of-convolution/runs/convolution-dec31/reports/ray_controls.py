"""Exact checks for the supplied planar witnesses, independent of the sign theorem."""

from fractions import Fraction as F
from itertools import product


def score(i, point):
    x, y = point
    return 2 * i * x - y


def point_at(i, level, step):
    t = 1 + level * step
    return i * t, i * i * t


def check(k, bits):
    levels = 2**bits
    step = F(1, 4 * k**2 * levels)
    corners = list(product([F(-1, 4), F(1, 4)], repeat=2))
    probes = range(1, k + 1)
    seen = set()
    for word in product(range(levels), repeat=k):
        outer = [point_at(i, h, step) for i, h in zip(probes, word)]
        trace = []
        for i, h in zip(probes, word):
            a = outer[i - 1]
            assert all(score(i, x) < i**2 for x in corners + outer if x != a)
            for j in range(levels - 1):
                z = point_at(i, F(2 * j + 1, 2), step)
                if j < h:
                    weight = z[0] / a[0]
                    assert 0 < weight < 1 and z[1] == weight * a[1]
                    assert (1 - weight) / 4 >= step / 10
                else:
                    assert score(i, z) - score(i, a) >= (2 * i + 1) * step / 10
                trace.append(j < h)
        seen.add(tuple(trace))
    assert len(seen) == levels**k
    return len(seen), k * (levels - 1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for case in ((6, 1), (4, 2), (3, 3)):
        print(case, "traces and noncentral probes", *check(*case))
