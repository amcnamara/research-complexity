"""Exact finite controls for a nested pair W <= U. No sampled matrices."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod


def pt(i):
    return F(2)**i


@lru_cache(None)
def law(length, w, u, cuts):
    """Measure successive projected ranks in a uniform spanning list.

    The growth on U maps onto that on W. The quotient kernel has
    dimension u-w. Count all ordered lists that span the u-space.
    """
    assert 0 <= w <= u <= length
    assert all(0 <= x <= length for x in cuts)
    states = {(0, 0, ()): 1}
    for row in range(length):
        after = defaultdict(int)
        for (i, j, history), count in states.items():
            if row in cuts:
                history += ((i, j),)
            low, mid, high = 1 << j, 1 << (u-w+i), 1 << u
            for a, b, multiplicity in (
                    (i, j, low), (i, j+1, mid-low), (i+1, j+1, high-mid)):
                assert multiplicity >= 0
                if multiplicity and u-b <= length-row-1:
                    after[a, b, history] += count * multiplicity
        states = after
    total = prod((1 << length)-(1 << k) for k in range(u))
    assert sum(states.values()) == total
    dist = []
    for (i, j, history), count in states.items():
        assert (i, j) == (w, u)
        if length in cuts:
            history += ((i, j),)
        dist.append((history, F(count, total)))
    return tuple(dist)


def mix(points, tests):
    """Endpoints are (cut, rank W, rank U). Return observations in order."""
    laws = []
    for (a, l, m), (b, v, z) in zip(points, points[1:]):
        cuts = tuple(x-a for x in tests if a < x <= b)
        if cuts:
            laws.append([(tuple((l+i, m+j) for i, j in h), p)
                         for h, p in law(b-a, v-l, z-m, cuts)])
    for sample in product(*laws):
        yield ((tuple([(0, 0)] if 0 in tests else []) +
                sum((h for h, _ in sample), ())), prod(p for _, p in sample))


def exact_blocks():
    count = 0
    for length in range(1, 10):
        for u in range(length+1):
            for w in range(u+1):
                for x in range(length+1):
                    d = k = F(0)
                    for ((i, j),), p in law(length, w, u, (x,)):
                        d += (2**(x-i)-1)*p
                        k += (2**(u-j)-1)*p
                    assert d == F((2**(length-w)-1)*(2**x-1), 2**length-1)
                    assert k == F((2**u-1)*(2**(length-x)-1), 2**length-1)
                    count += 1
    print("one-block moment pairs", count)


def endpoints(R):
    """All attainable rank quadruples at the middle and final cuts."""
    c, n = 4*R, 8*R
    for rho in range(n-R+1):
        for delta in range(min(2, R)+1):
            tau = rho+delta
            for i in range(min(c, max(0, rho-R)), min(rho, c)+1):
                for j in range(i, min(c, i+delta)+1):
                    if tau-j <= max(0, rho+R-c):
                        yield (0, 0, 0), (c, i, j), (n, rho, tau)


def full(k, length):
    return prod(1-pt(j-length) for j in range(k))


def plateau(R, r):
    side = full(R, 2*R) / full(R, 4*R)
    center = full(2*R-r, 2*R)*full(r, 2*r) / full(2*R, 4*R)
    return 1-side*side*center


def two_stages(R):
    count = shapes = 0
    worst = F(0)
    mids = (2*R, 6*R)
    for points in endpoints(R):
        shapes += 1
        n, rho, tau = points[-1]
        first = list(mix(points, mids))
        for r in range(1, R+1):
            x, y = max(0, rho-r), rho+r
            d = k = union = overlap = mass = F(0)
            for mid, p in first:
                ends = (points[0], *((t, *m) for t, m in zip(mids, mid)), points[-1])
                for ((i, _), (_, j)), q in mix(ends, (x, y)):
                    mass += p*q
                    d += p*q*(2**(x-i)-1)
                    k += p*q*(2**(tau-j)-1)
                    union += p*q*(i < x or j < tau)
                    overlap += p*q*(i < x and j < tau)
            assert mass == 1 and overlap <= union <= d+k
            if rho == tau == 4*R and points[1][1] == 3*R:
                assert union == plateau(R, r)
            bound = (1+pt(-R))*pt(-r)+pt(-R)
            assert d <= bound and k <= bound * pt(tau-rho)
            worst = max(worst, union/((1+pt(tau-rho))*pt(-r)))
            count += 1
    print("R", R, "shapes", shapes, "joint tests", count,
          "max normalized failure", round(float(worst), 6))


def adverse():
    # At the first grid boundary all unshifted blocks preserve a rank fault.
    # With the shift, even the ideal input profile has order 2^-r failure.
    for R in range(2, 10):
        for r in range(1, R):
            x = 4*R-r
            assert 4*R-R < x <= 4*R
            m = 2*R-r
            loss = sum(p for ((i, _),), p in law(4*R, 2*R, 2*R, (m,)) if i < m)
            assert pt(-r-4) <= loss <= pt(-r)
    print("adverse grid and matching exponent checks", 36)
    for R in (8, 16, 32, 64):
        ratios = [plateau(R, r) / (2*pt(-r)) for r in (R//2, R)]
        print("plateau", R, "separated/equal", *(float(x) for x in ratios))


if __name__ == "__main__":
    exact_blocks()
    for radius in (1, 2, 3, 4):
        two_stages(radius)
    adverse()
