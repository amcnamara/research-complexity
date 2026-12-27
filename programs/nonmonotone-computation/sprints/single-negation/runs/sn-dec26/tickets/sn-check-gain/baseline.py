"""Exact finite controls for the gain above the balanced cut guarantee."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb


def bit(table, x):
    return (table >> x) & 1


@lru_cache(None)
def positive(n):
    if not n:
        return (0, 1)
    return tuple(u | (v << (1 << (n - 1)))
                 for u, v in product(positive(n - 1), repeat=2)
                 if not u & ~v)


def baseline(n):
    return Fraction(1, 2) + Fraction(n*n//4, n*(n - 1))


def colors(n):
    return [x for x in range(1 << n) if abs(2*x.bit_count() - n) <= 1]


def cut_control(n):
    # Uniform on the middle level(s), with both orientations for odd n.
    masks = colors(n)
    err = (1 - baseline(n)) * len(masks)
    assert max(k * (n - k) for k in range(n + 1)) == n*n//4
    for i, j in combinations(range(n), 2):
        e = (1 << i) | (1 << j)
        assert sum((x & e) == 0 for x in masks) == err
        assert sum((x & e) == e for x in masks) == err
    # Adjacent odd and even dimensions share the same finite correction.
    assert baseline(n) == Fraction(3, 4) + Fraction(1, 4*(n if n % 2 else n-1))
    assert (baseline(n) == baseline(n+1)) == bool(n % 2)
    return len(masks) * comb(n, 2)


def whole_cube(n):
    # A and D are the two ordered positive cofactors. Every ordered pair
    # is realizable by H(x,z) = A(x) OR (D(x) AND z).
    up = set(positive(n))
    pairs = [(1 << i, 1 << j) for i, j in combinations(range(n), 2)]
    count = tests = tight = 0
    masks = colors(n)
    cap = (1 - baseline(n)) * len(masks)
    for a, d in product(up, repeat=2):
        if a & ~d:
            continue
        choices = {}
        for x in range(1 << n):
            if bit(a, x) or not bit(d, x):
                continue
            hi = sum(1 << i for i in range(n) if bit(a, x | (1 << i)))
            lo = sum(1 << i for i in range(n) if bit(d, x & ~(1 << i)))
            assert not hi & ~lo
            choices[x] = [(c, hi | (lo & c)) for c in masks]
        for g in up:
            f = a | (d & ~g)
            if f not in up:
                continue
            count += 1
            for x, vectors in choices.items():
                truth, before = bit(f, x), bit(g, x)
                assert truth == 1 - before
                for i, j in pairs:
                    e = i | j
                    # All right hand sides read the original x.
                    assert bit(g, (x & ~e) | (0 if truth else e)) == before
                    errors = 0
                    for c, vec in vectors:
                        after = (x & ~e) | (e & ~vec)
                        if bit(g, after) != before:
                            assert x & e == c & e == (0 if truth else e)
                            errors += 1
                        tests += 1
                    assert errors <= cap
                    tight += errors == cap
    return count, tests, tight


def wrong_updates():
    # A=G=OR and D=1 make f constant one with a pivot at 00.
    # Using the complementary colors alone raises G for both balanced cuts.
    a = g = 14
    d = 15
    assert a | (d & ~g) == 15 and not bit(a, 0)
    for c in colors(2):
        assert bit(g, 3 & ~c) != bit(g, 0)
        tagged = sum(1 << i for i in (0, 1) if bit(a, 1 << i) or bit(c, i))
        assert bit(g, 3 & ~tagged) == bit(g, 0)
    # G=AND, A=G, D=1. Re-evaluating the swap vector after the first
    # replacement misses the failure on this true pivot in either order.
    g = 8
    def replace(x, mask):
        vec = 2*bit(x, 0) + bit(x, 1)
        return (x & ~mask) | (mask & ~vec)
    assert bit(g, replace(0, 3)) != bit(g, 0)
    for i, j in ((1, 2), (2, 1)):
        assert bit(g, replace(replace(0, i), j)) == bit(g, 0)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("pairs times balanced colors", sum(cut_control(n) for n in range(2, 14)))
    for n in (2, 3):
        print("N, sources, color tests, tight requests", n, *whole_cube(n))
    wrong_updates()
