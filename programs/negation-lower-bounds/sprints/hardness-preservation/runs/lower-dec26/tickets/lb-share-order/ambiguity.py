"""Exact checks on the ambiguity of rank profiles under tree and graph order."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd


def rows(r, Q, h, s, ties):
    """A threshold row for each tree word, with three free tie layers."""
    def test(x, k):
        if abs(k - s) > 1:
            return int(k > s)
        degree = x.bit_count() + k
        return int(degree > h + s or (degree == h + s and x in ties))

    out = []
    for x in range(1 << r):
        b = next((k for k in range(Q + 1) if test(x, k)), Q + 1)
        assert all(test(x, k) == (k >= b) for k in range(Q + 1))
        out.append(b)
    assert all(out[x] >= out[x | (1 << i)] for i in range(r) for x in range(1 << r))
    return out


def pins(r, Q, table):
    """Read both pins of every bit on all remaining weights by enumeration."""
    observed = Counter()
    for x, b in enumerate(table):
        for z in range(1 << Q):
            if z.bit_count() < b:
                continue
            word = x << Q | z
            for i in range(r + Q):
                bit = word >> i & 1
                observed[i, bit, word.bit_count() - bit] += 1
    return observed


def cycle(r, x):
    return {(x >> i | x << (r-i)) & ((1 << r)-1) for i in range(r)}


def regular(r, h, count):
    out = set()
    for positions in combinations(range(r), h):
        orbit = cycle(r, sum(1 << i for i in positions))
        if len(orbit) == r and out.isdisjoint(orbit):
            out.update(orbit)
            if len(out) == r * count:
                return out
    raise AssertionError("insufficient full orbits")


def trade(Q, s):
    return ((Q-s+1)*(Q-s), 2*s*(Q-s), s*(s+1))


def small():
    # One square on the four labeled tree bits, versus all singletons and triples.
    left = rows(4, 2, 2, 1, {x for x in range(16) if x.bit_count() % 2})
    right = rows(4, 2, 2, 1, cycle(4, 3))
    assert pins(4, 2, left) == pins(4, 2, right)
    assert Counter(left) != Counter(right)
    print("six-bit counts by cutoff", sorted(Counter(left).items()),
          sorted(Counter(right).items()))
    # Also test the full-orbit formula with a nonconstant graph column on either side.
    r, Q, h, s = 11, 4, 5, 2
    a, b, c = trade(Q, s)
    left = rows(r, Q, h, s, regular(r, h+1, a) | regular(r, h-1, c))
    right = rows(r, Q, h, s, regular(r, h, b))
    assert pins(r, Q, left) == pins(r, Q, right)
    assert Counter(left) != Counter(right)
    print("fifteen-bit pins agree")


def capacities():
    checked = 0
    for w in range(12, 129):
        Q = comb(w, 2)
        for r in ((199*Q+99)//100, 2*Q):
            for s in (w//2, w, 2*w):
                h = r*s//Q
                counts = trade(Q, s)
                masses = [comb(Q, s+z)*v for z, v in zip((-1, 0, 1), counts)]
                assert masses[1] == 2*masses[0] == 2*masses[2]
                scales = []
                for t, v in zip((h+1, h, h-1), counts):
                    short = sum(comb(r//k, t//k) for k in range(2, gcd(r, t)+1)
                                if r % k == 0 and t % k == 0)
                    scales.append((comb(r, t)-short)//(r*v))
                copies = min(scales)
                assert copies > 0
                assert Fraction(r*copies*counts[1], comb(r, h)) > Fraction(1, 4)
                checked += 1
    print(checked, "capacity tests")


if __name__ == "__main__":
    small()
    capacities()
