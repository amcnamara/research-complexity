"""Integer envelopes for the construction and threshold grouping in transfers.md."""
from itertools import product
from math import factorial


def exponents():
    old_degree = 8**17
    log_positive_cap = 45
    assert factorial(16) + 1 <= 2**log_positive_cap
    log_holes = 2 + 3*log_positive_cap + 2*5000*10**7*128
    log_pigeons = log_holes + 48*log_holes
    assert log_pigeons < 10**15 < 54 * 400 * old_degree
    assert 5000*10**7*130 <= 601*40*old_degree
    # Use the worst ratio between log2(K) and B.
    for B in (128, 129, 2**32, 2**2000):
        # Twice log2(2 sqrt(K)) is bounded by 2 + B - 128.
        assert 2 + B - 128 <= 2*(5000*B - 4999*B)
        assert 1300*B + 1 + 50 + 8*51 + 1 + 1 < 2000*B
        assert 46 + (B-128) - 3*B < -B
    print("log2 length envelopes", log_holes, log_pigeons)


def sums_and_guards():
    # Multiple comparisons per predecessor, some repeated and some constant.
    flags = [(0, 1), (1, 3), (1, 2), (0, 1), (1, 1), (0, 2), (0, 0), (1, 4)]
    r = len(flags)
    checks = 0
    for chosen in range(1 << r):
        groups = [[(j, theta) for j, (i, theta) in enumerate(flags)
                   if i == u and chosen >> j & 1] for u in range(2)]
        for v in product(range(4), repeat=2):
            mask = sum(1 << j for j, (i, t) in enumerate(flags) if v[i] >= t) & chosen
            assert (mask == chosen) == all(v[i] >= max((t for j, t in g), default=-1)
                                           for i, g in enumerate(groups))
            assert bool(mask) == any(v[i] >= min((t for j, t in g), default=5)
                                      for i, g in enumerate(groups))
            for sign in (-1, 1):
                pieces = [[sum((1 << r) + sign*(1 << j) for j, t in g if x >= t)
                           for x in range(4)] for g in groups]
                assert all(z == sorted(z) for z in pieces)
                assert sum(z[v[i]] for i, z in enumerate(pieces)) == (
                    (1 << r) * mask.bit_count() + sign * mask)
                checks += 1
    print("grouped score checks", checks)


def selector():
    count = 0
    for v in range(24, 1400):
        N = v*(v-1)//2
        for h in range(1, v//24+1):
            r = (v+24*h-1)//(24*h)
            s = (v+7)//8
            assert 3*h*r + s <= v//2
            assert 96*h*r*s >= N
            count += 1
    print("selector capacities", count)


if __name__ == "__main__":
    exponents()
    sums_and_guards()
    selector()
