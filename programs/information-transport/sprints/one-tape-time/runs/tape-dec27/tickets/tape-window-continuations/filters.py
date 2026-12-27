"""Finite arithmetic tests for partial continuation demands. Standard library only."""
from itertools import combinations
from math import comb
from random import Random

from trie import permute


def image(x, m):
    bits = tuple((x >> j) & 1 for j in reversed(range(m)))
    y = 0
    for e in permute(bits):
        y = y * 2 + e
    return y


def separate(pairs, m):
    """A small nondivisor of the product also avoids every factor."""
    value = 1
    for x, z in pairs:
        assert x != z
        value *= abs(x-z)
    K = m * len(pairs)
    assert value.bit_length() <= K+1
    return next(d for d in range(2, 4*(K+1)+1) if value % d)


def feed(x, m, d):
    r = 0
    for j in reversed(range(m)):
        v = 2*r + ((x >> j) & 1)
        r = v-d if v >= d else v
        assert 0 <= r < d
    assert r == x % d
    return r


def check(A, m, radius, full=False):
    keys = separate(list(combinations(A, 2)), m)
    expected = [image(x, m) for x in A]
    assert len(set(expected)) == len(A)
    masks = [sum(1 << i for i in positions) for k in range(1, radius+1)
             for positions in combinations(range(m), k)]
    assert len(masks) == sum(comb(m, k) for k in range(1, radius+1))
    bad = {y: ({y ^ t for t in masks} | (set(expected) - {y})) for y in expected}
    modulus = separate([(y, u) for y in expected for u in bad[y]], m)
    table = [(x % keys, y % modulus) for x, y in zip(A, expected)]
    counts = [0, 0]
    for x, y in zip(A, expected):
        key = feed(x, m, keys)
        [target] = [z for k, z in table if k == key]
        assert target == feed(y, m, modulus)
        assert all(u % modulus != target for u in bad[y])
        counts[0] += len(bad[y])
        if full:
            accepted = [z for z in range(1 << m) if z % modulus == target]
            assert y in accepted and set(accepted).isdisjoint(bad[y])
            counts[1] += len(accepted)-1
        else:
            for u in bad[y]:
                assert feed(u, m, modulus) != target
    return counts


if __name__ == "__main__":
    all_bad, unchecked = 0, 0
    for A in combinations(range(256), 2):
        number, extra = check(A, 8, 1, full=True)
        all_bad += number
        unchecked += extra
    assert unchecked > 0
    print("all 32640 pairs at length 8, forbidden rejected", all_bad,
          "unconstrained wrong acceptances", unchecked)
    rng = Random(891)
    for m, M in ((27, 3), (64, 4)):
        total = sum(check(sorted({rng.getrandbits(m) for _ in range(M)}), m, 2)[0] for _ in range(4))
        print("length", m, "forbidden rejected", total)
