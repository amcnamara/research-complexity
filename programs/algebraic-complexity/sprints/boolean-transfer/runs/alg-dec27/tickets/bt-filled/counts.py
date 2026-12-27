"""Finite counting tests for equations (5)-(7) and (15). No grid witness search."""
from itertools import product
from math import comb, gcd


def labels():
    # Adjacent tile sites with two internal edges each. They share one edge.
    # Each of the two legs at each site has two possible values.
    q, v = 3, 2
    H = q**2 * v**2
    events = [0] * (2 * H)
    fibers = []
    for dy, dz, left, right in product(range(q), range(q), range(v*v), range(v*v)):
        fibers.append(0)
        for x in range(q):
            y, z = (x + dy) % q, (x + dz) % q
            state = 1 << ((len(fibers) - 1) * q + x)
            fibers[-1] |= state
            events[(x*q + y)*v*v + left] |= state
            events[H + (x*q + z)*v*v + right] |= state
    total = q * len(fibers)
    assert all(e.bit_count() * H == total for e in events)
    assert any(a & b for a in events[:H] for b in events[H:])
    branches = 0
    # Each prefix can be a list of distinct tests on the all-miss branch.
    for step in (1, 5, 37, 71):
        assert gcd(step, len(events)) == 1
        for first in range(len(events)):
            hits = cost = 0
            for i in range(len(events)):
                cost += total - hits.bit_count()
                hits |= events[(first + step*i) % len(events)]
                # With three bases a short list contributes one unhit state
                # for exactly two exclusions, and none for three.
                short = sum((hits & f).bit_count() == 2 for f in fibers)
                h = min(i+1, H)
                assert 2 * cost >= total * h
                assert H * hits.bit_count() <= total * h
                assert H * short <= 2 * total * h
                assert H * (short + hits.bit_count()) <= 6 * cost
                branches += 1
    return branches


def pool():
    # Given any sequence of distinct tested positions, count all unseen
    # completions for each possible ordered history of their binary answers.
    histories = 0
    for n in range(12, 33):
        for k in range(2, n//2 + 1):
            for length in range(n//4):
                for history in range(1 << length):
                    seen = history.bit_count()
                    remaining = k-1-seen
                    if remaining < 0:
                        continue
                    count = comb(n-length, remaining)
                    fresh = comb(n-length-1, remaining-1) if remaining else 0
                    assert n * fresh <= 2 * (k-1) * count
                    # For each full choice of enabled entries the spare is
                    # uniform over all disabled ones, including tested zeros.
                    disabled = n-k+1
                    seen_zeros = length-seen
                    assert n * seen_zeros <= 2 * length * disabled
                    if 2*seen < k-1:
                        assert remaining >= k//2 - 1
                        assert disabled - seen_zeros >= 1
                    histories += 1
    return histories


def batches():
    checks = 0
    for alphabet in range(4, 101):
        low = alphabet // 2
        for k in range(2, alphabet**2+1):
            capacity = k // 2
            assert capacity - 1 <= (k-1)//2
            for size in range((low+1)//2, low+1):
                groups = (size + capacity - 1) // capacity
                assert groups * min(k, alphabet) <= 9 * size
                checks += 1
    return checks


if __name__ == "__main__":
    print(labels(), "correlated prefixes,", pool(), "pool histories,",
          batches(), "batch bounds")
