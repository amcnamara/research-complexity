"""Exact small finite checks of the expected log trace argument."""
from itertools import product
from math import comb
from functools import lru_cache


@lru_cache(None)
def signed(m, traces):
    # Max signed sum, then max absolute signed sum. Check every shattered set.
    patterns = range(1 << m)
    maxima = []
    absolute = 0
    for positions in patterns:
        rewards = [2*(positions & s).bit_count() - s.bit_count() for s in traces]
        maxima.append(max(rewards))
        absolute += max(map(abs, rewards))
    for d in patterns:
        if len({t & d for t in traces}) != 1 << d.bit_count():
            continue
        # The maximizers may depend on signs. Flip the signs off d.
        off = d ^ ((1 << m)-1)
        for signs in patterns:
            assert maxima[signs]+maxima[signs ^ off] >= 2*(signs & d).bit_count()
        assert 2*sum(maxima) >= d.bit_count()*(1 << m)
    return sum(maxima), absolute


def census():
    rows = families = 0
    for m in range(1, 5):
        for mask in range(1, 1 << 8):
            F = [i for i in range(8) if mask >> i & 1]
            raw = high = absolute = 0
            for xs in product(range(3), repeat=m):
                trace = {s: sum(((s >> x) & 1) << i for i, x in enumerate(xs)) for s in F}
                a, b = signed(m, tuple(sorted(set(trace.values()))))
                high += a
                absolute += b
                raw += max(abs(3*t.bit_count()-m*s.bit_count()) for s,t in trace.items())
                rows += 1
            # Sum of unnormalized deviations has denominator 3.
            assert raw*(1 << m) <= 6*absolute
            base = sum(comb(m, i)*abs(m-2*i) for i in range(m+1))
            assert 3*high <= 3*(3**m)*base + 2*raw*(1 << m)
            families += 1
    return families, rows, signed.cache_info().currsize


def column_test():
    # For J independent fair columns all 2^m traces are equally likely.
    # At fixed m the union bound on missing any gives a rational test
    # of the reversed-limit pitfall.
    count = 0
    for m in range(1, 11):
        q = 1 << m
        j = 4*m*q
        assert q*((q-1)**j)*2**m < q**j
        count += 1
    return count


if __name__ == "__main__":
    print("families by sample size, ordered samples, distinct trace families", *census())
    print("independent-column limit checks", column_test())
