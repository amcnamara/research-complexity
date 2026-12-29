"""Finite checks for the charging proof and the ordered selector construction."""

from itertools import combinations
from math import isqrt


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def all_witnesses(y, z):
    gains = z & ~y
    for j in bits(y & ~z):
        before = gains & -j
        if before.bit_count() == 1:
            yield before, j


def test_charges(k):
    n = 1 << k
    pairs = list(combinations(reversed(list(bits(n-1))), 2))
    matchings = [m for r in range(1, k//2 + 1) for m in combinations(pairs, r)
                 if len({i for e in m for i in e}) == 2*r]
    # A pair of words can require more than one edge.
    edges = {(y, z): set(all_witnesses(y, z)) for y, z in combinations(range(n), 2)}
    total = charged = 0
    for mask in range(1 << n):
        words = [i for i in range(n) if mask >> i & 1]
        forced = set().union(*(edges[p] for p in combinations(words, 2)))
        for matching in matchings:
            if not forced.isdisjoint(matching):
                continue
            total += 1
            occupied = set(words)
            h = 0
            for x in words:
                for i, j in matching:
                    if x & i and x & j:
                        h += 1
                        a = i if any((z ^ x) < 2*j and not z & j for z in words) else j
                        assert not any((y ^ x) < 2*a and x & ~y == a for y in words)
                        assert x ^ a not in occupied
                        occupied.add(x ^ a)
            charged += h
            r, d = len(matching), len(words)
            assert len(occupied) == d+h <= n
            assert (4*h - r*d)**2 <= 3*r*d*n and (r+1)*d <= 10*n
    return total, charged


def coded(r):
    bound = isqrt(4*r**3)
    sums = [sum(i+1 for i in range(r) if a >> (r-1-i) & 1) for a in range(1 << r)]
    data = [a for a, t in enumerate(sums) if abs(2*t - r*(r+1)//2) <= bound]
    assert len(data)*4 >= 3*(1 << r)
    top = max(sums[a] for a in data)
    h = (bound+1).bit_length()
    words = []
    for a in data:
        v = top - sums[a]
        assert 0 <= v < 1 << h
        header = 4*v + (1 if a.bit_count() % 2 else 2)
        words.extend((((a << (h+2)) | header) << r) | b for b in range(1 << r))
    k = 2*r+h+2
    assert words == sorted(set(words))
    for i in range(r):
        j = 1 << i
        exclude = j << (r+h+2)
        allowed = ((1 << k) - 2*j) ^ exclude
        for p, z in enumerate(words):
            if not z & j:
                assert all((z & ~y & allowed) for y in words[:p] if y & j)
    # Evaluate each positive term through the selected rank, including the current one.
    for p, z in enumerate(words):
        actual = 0
        for j in reversed(list(bits((1 << k)-1))):
            allowed = (1 << k) - 2*j
            if j < 1 << r:
                allowed ^= j << (r+h+2)
            if any(y & j and not (actual & ~y & allowed) for y in words[:p+1]):
                actual |= j
        assert actual == z
    return len(words)


if __name__ == "__main__":
    assert (4, 1) in set(all_witnesses(1, 4))
    assert (4, 1) not in set(all_witnesses(1, 2)) | set(all_witnesses(2, 4))
    for size in range(1, 5):
        print(size, test_charges(size), coded(size))
