"""Finite exact checks for the silent-face adverse test. No LP calls."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

N, R = 24, 4
K = 1 << R
LABELS = range(N)
BLOCKS = [i // 6 for i in LABELS]
MASKS = list(combinations(LABELS, R))


def rainbow(h, t):
    return len({h[i] for i in t}) == R


def colors():
    # Fixed sample. Verify the covering and uniqueness properties separately.
    rng = Random(271828)
    maps = [BLOCKS]
    for a, b in combinations(range(R), 2):
        pool = list(range(R)) * 3
        for _ in range(96):
            rng.shuffle(pool)
            z = iter(pool)
            h = [0 if j in (a, b) else next(z) for j in BLOCKS]
            assert min(h.count(j) for j in range(R)) >= 3
            maps.append(h)
    return maps


def parity(h, x):
    u = 0
    for i in LABELS:
        if x >> i & 1:
            u ^= 1 << h[i]
    return u


def completions(t, anchor):
    assert not any(anchor >> i & 1 for i in t)
    return [anchor + sum(1 << i for i, v in zip(t, bits) if v)
            for bits in product((0, 1), repeat=R)]


def coverage(maps):
    unique = 0
    touched = set()
    for t in MASKS:
        h = next(h for h in maps if rainbow(h, t))
        xs = completions(t, 0)
        assert len({parity(h, x) for x in xs}) == K
        # At zero all corrected parity masses vanish. For every other
        # inequality positive at zero, the same bit values recur.
        assert all(sum(not (x >> i & 1) for x in xs) >= K // 2
                   for i in t)
        if rainbow(BLOCKS, t):
            assert not any(rainbow(g, t) for g in maps[1:])
            if 0 not in t:
                unique += 1
                touched.update(parity(BLOCKS, x) for x in completions(t, 1))
    assert unique == 5 * 6**3 and len(touched) == K
    print("colorings, all masks, sentinel transversals, payers:",
          len(maps), len(MASKS), unique, len(touched))


def prime_list():
    ps = []
    for j in range(2, 10000):
        if all(j % p for p in ps if p * p <= j):
            ps.append(j)
            if len(ps) == N * N + 1:
                return ps
    raise AssertionError()


def represented(h, u, t, anchor):
    y = anchor
    for i in t:
        other = sum((anchor >> j) & 1 for j in LABELS if h[j] == h[i] and j != i)
        y |= (((u >> h[i]) ^ other) & 1) << i
    return y


def moments(maps, t, anchor, primes):
    # Sparse equality of complete feature vectors, including unused entries.
    xs = completions(t, anchor)
    h = next(h for h in maps if rainbow(h, t))
    for x in xs:
        y = represented(h, parity(h, x), t, anchor)
        assert x == y
        bits = [y >> j & 1 for j in LABELS]
        assert all(bits[i] * bits[j] == (x >> i & 1) * (x >> j & 1)
                   for i, j in combinations(LABELS, 2))
        isolated = 0
        for p in primes:
            a = 0
            for i, b in enumerate(bits):
                a = (a + b * (1 << i)) % p
            assert a == x % p
            assert [j for j in LABELS if bits[j]] == [j for j in LABELS if x >> j & 1]
            isolated += sum(v % p == a for v in xs) == 1
        assert isolated > 0
    # The support of each nonconstant paid inequality on deterministic words.
    # Signed consistency slacks have exactly the support of their bit guard.
    positive = [tuple(x == 0 for x in xs)]
    for g in maps:
        us = [parity(g, x) for x in xs]
        positive.extend(tuple(x != 0 and v == u for x, v in zip(xs, us))
                        for u in range(K))
    positive.extend(tuple((x >> i & 1) == b for x in xs)
                    for i in LABELS for b in range(2))
    private = [(j, row.index(True)) for j, row in enumerate(positive) if sum(row) == 1]
    if anchor == 0:
        assert [j for j, i in private if xs[i] == 0] == [0]
    if anchor and rainbow(BLOCKS, t):
        assert sorted(private) == sorted((1 + parity(BLOCKS, x), i)
                                         for i, x in enumerate(xs))
    return xs


def padding(xs):
    t = F(13, 7)
    w = [F(i+1, sum(range(1, K+1))) for i in range(K)]
    for i, j in product(range(K), repeat=2):
        a = (int(i == j) + t * w[i]) / (1+t)
        b = t * w[i] / (1+t)
        assert (1+t) * (a-b) == int(i == j)
    assert len(set(xs)) == K


def failure(maps):
    # For each character separately every color has an unfixed bit.
    for h in maps:
        for j in (1, 2):
            assert {h[i] for i in LABELS if i not in (0, j)} == set(range(R))
    density = [1 - 2 * (-1)**(a+b) + (-1)**(a+c)
               for a, b, c in product((0, 1), repeat=3)]
    assert sum(density) == 8 and density[0] == 0 and max(map(abs, density)) <= 4
    assert all(sum(w for j, w in enumerate(density) if j >> i & 1) == 4
               for i in range(3))
    pair = F(sum(density[6:]), 8)
    assert pair == F(-1, 4)
    gain = -pair - F(N-R, 16*N)
    assert gain > 0
    print("signed pair and strict support excess witness:", pair, gain)


if __name__ == "__main__":
    maps = colors()
    coverage(maps)
    ps = prime_list()
    tests = [((1, 6, 12, 18), 1), ((1, 6, 12, 19), 1),
             ((0, 1, 2, 3), 0), ((1, 4, 14, 23), 0),
             ((2, 7, 12, 16), 1825), ((1, 6, 12, 19), 0)]
    for mask, prefix in tests:
        padding(moments(maps, mask, prefix, ps))
    print("complete words, prime blocks per word, scaled differences:",
          len(tests)*K, len(ps), len(tests)*K*K)
    failure(maps)
