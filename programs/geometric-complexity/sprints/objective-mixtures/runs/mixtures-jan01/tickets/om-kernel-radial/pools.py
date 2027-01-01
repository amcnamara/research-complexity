"""Numerical controls for the covering estimate on subset-pair losses."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb


def sets(m, q):
    return [sum(1 << i for i in I) for I in combinations(range(m), q)]


def small():
    traced = covered = assigned = 0
    for m in range(1, 10):
        for q in range(m+1):
            u = min(m, 2*q)
            pools = sets(m, u)
            columns = sets(m, q)
            expected = comb(m-q, u-q)
            near = (1 + q + comb(q, 2)) << (u-q)
            for w in columns:
                eligible = [p for p in pools if not w & ~p]
                assert len(eligible) == expected
                covered += len(eligible)
                p = eligible[0]
                images = set()
                for a in range(1 << m):
                    trace = a & p
                    assert (trace & w) == (a & w)
                    if (trace & w).bit_count() <= 2:
                        images.add(trace)
                    traced += 1
                assert len(images) == near
                assigned += 1
    print('memberships, columns, entries', covered, assigned, traced)


def counts():
    checks = 0
    for m in range(1, 257):
        small_sum = Q(0)
        large_sum = 0
        for q in range(m+1):
            u = min(m, 2*q)
            assert comb(m, u) * comb(u, q) == comb(m, q) * comb(m-q, u-q)
            assert 4**q <= (2*q+1)*comb(2*q, q)
            if u == 2*q:
                term = Q(comb(m, q)*2**q, comb(2*q, q))
                assert term <= Q((2*q+1)*comb(m, q), 2**q)
                small_sum += term
            else:
                assert 2**(m-q) <= Q(3, 2)**m
                large_sum += 2**(m-q)
            checks += 1
        assert small_sum + large_sum <= 2*(m+1)*Q(3, 2)**m
        assert 2**(m//2) <= Q(3, 2)**m
    print('layers', checks)


if __name__ == "__main__":
    small()
    counts()
