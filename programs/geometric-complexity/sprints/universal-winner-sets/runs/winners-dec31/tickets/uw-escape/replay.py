"""Finite integer checks for the overmarked pool examples, no price input."""

from itertools import combinations
from math import isqrt


def fixtures(n):
    k = 1 << (n.bit_length() - 1)
    words = range(1 << n)
    if n <= 4:
        # Each deletion from every (k+1)-pool. The price docks the omitted
        # word once at a private indicator, without crossing the reader band.
        for group in combinations(words, k + 1):
            pool = set(group)
            yield pool, [pool - {x} for x in group]
    elif n <= 7:
        # Both ends of one fixed exchange, with an accepted outsider at both.
        for x in words:
            if x & (1 | 8 | 16) == 0:
                context = {3, 5, x}
                yield context | {8, 16}, [context | {8}, context | {16}]
    else:
        assert n == 9
        # The low six bits give 15 pairs. Five odd pairs are common to all lists.
        pool = {x for x in range(64) if x.bit_count() == 2}
        core = {x for x in pool if x & 1}
        assert 5 * len(pool) <= n*n and len(core) == 5
        yield pool, [core.union(s) for s in combinations(sorted(pool - core), 3)]


def check(n):
    assert n in (2, 3, 4, 5, 6, 7, 9)
    words = range(1 << n)
    L = n*n + 1
    primes = [p for p in range(2, 500)
              if all(p % i for i in range(2, isqrt(p)+1))][:L]
    assert len(primes) == L
    D = n*(n+1)//2 + (n+1)*sum(primes)
    unit = 128 * D * L
    step = L  # unit/(128 D)
    used, empty, bit, off = -unit//16, -unit//8, -unit//(8*L), -unit
    # Every test has T = 1. Prices and thresholds here are scaled by unit.
    for price in (used, used-step, empty, bit, bit+unit//2, off, used-unit//2):
        read = min(unit, max(0, 2*unit + 4*price))
        assert price != 0 and read == (0 if price in (off, used-unit//2) else unit)

    totals = dict(pools=0, lists=0, false_OR=0, null_shift=0, loss_shift=0)
    for pool, lists in fixtures(n):
        totals['pools'] += 1
        bins = {}
        for p in primes:
            for x in pool:
                bins.setdefault((p, x % p), []).append(x)
        private = {xs[0]: key for key, xs in bins.items() if len(xs) == 1}
        assert private.keys() == pool and len(bins) < sum(primes)
        # Empty buckets also read occupied and contribute the all-zero word.
        reports = {}
        for key, xs in bins.items():
            mask = 0
            for x in xs:
                mask |= x
            reports[key] = mask
        candidates = set(reports.values()) | {0}
        assert pool <= candidates
        if 5 <= n <= 7:
            assert reports[2, 1] == 7 and 7 in candidates - pool
        if n == 9:
            assert reports[2, 1] == 63 and 63 in candidates - pool

        # Direct dot products at the pool center, charging every active bit.
        center = []
        for x in words:
            value = (unit//8) * x.bit_count()
            for p in primes:
                key = (p, x % p)
                mask = reports.get(key, 0)
                value += used if key in reports else empty
                value += bit * (x & mask).bit_count() + off * (x & ~mask).bit_count()
            assert value == L*used if x in pool else value <= L*used - unit//16
            center.append(value)

        for winners in lists:
            totals['lists'] += 1
            assert len(winners) == 1 << (n.bit_length()-1)
            if n <= 4:
                p, a = private[next(iter(pool - winners))]
                scores = [center[x] - step * (x % p == a) for x in words]
            elif n <= 7:
                dock = 16 if 8 in winners else 8
                scores = [center[x] - step * bool(x & dock) for x in words]
            else:
                scores = [center[x] + step * sum((x & y) == y for y in winners)
                          for x in words]
            target = L*used + (step if n == 9 else 0)
            assert {x for x in words if scores[x] == target} == winners
            assert all(v <= target for v in scores)
            assert {x for x in candidates if scores[x] == target} == winners
            if any(x not in pool for x in reports.values()):
                totals['false_OR'] += 1

            # Reject one bucket. Witness equality at the price and strict
            # loss along its indicator (one unit smaller than the tie gap).
            for p in (2, 3):
                drop = {x for x in winners if x % p == 1}
                keep = winners - drop
                if not keep or not drop or not all(x & 1 for x in drop):
                    continue
                if p == 3 and n == 2:
                    continue
                totals['null_shift' if p == 2 else 'loss_shift'] += 1
                assert reports[p, 1] & 1
                surviving = {x for key, x in reports.items()
                             if key != (p, 1) and x % p != 1} | {0}
                assert keep <= surviving and surviving.isdisjoint(drop)
                shifted = [scores[x] + (unit//2)*((x & 1)-1)*(x % p == 1) for x in words]
                if p == 2:
                    assert shifted == scores
                else:
                    assert shifted[4] == scores[4] - unit//2
                assert {x for x in words if shifted[x] == target} == winners
                assert {x for x in surviving if shifted[x] == target} == keep
                assert {x for x in words if shifted[x] + (x % p == 1) > target} == drop
                assert all(shifted[x] + (x % p == 1) <= target for x in surviving)
    print(n, D, totals)


if __name__ == '__main__':
    for length in (2, 3, 4, 5, 6, 7, 9):
        check(length)
