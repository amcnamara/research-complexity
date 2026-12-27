"""Finite adverse checks for the two flags and repeated threshold construction.

Run with python3 -B checks.py. Truth tables store the output for set s at bit s.
"""

from functools import lru_cache
from itertools import product
from math import comb, prod


def bit(table, word):
    return (table >> word) & 1


def build(n, predicate):
    return sum(1 << w for w in range(1 << n) if predicate(w))


@lru_cache(None)
def tables(n):
    if n == 0:
        return (0, 1)
    halves = tables(n - 1)
    return tuple(lo | (hi << (1 << (n - 1)))
                 for lo, hi in product(halves, repeat=2) if not lo & ~hi)


def increasing(n, table):
    return all(bit(table, x) <= bit(table, x | (1 << i))
               for x in range(1 << n) for i in range(n))


def check_flags(n):
    """Strip unused labels. Check intersection iff totality, even for bad switches."""
    mask = (1 << n) - 1
    p, q = 1 << n, 2 << n
    a, b = (n + 1) // 2, n // 2 + 1
    small = [x for x in range(1 << (n + 2)) if x.bit_count() <= max(a, b)]
    good = bad = 0
    for A, B in product(tables(n), repeat=2):
        if A & ~B:
            continue
        ss = [x for x in small if x.bit_count() <= a and x & q
              and (x & p or bit(B, x & mask))]
        ts = [x for x in small if x.bit_count() <= b and x & p
              and (x & q or not bit(A, mask ^ (x & mask)))]
        F = build(n, lambda y: bit(A, y) or (bit(B, y) and 2 * y.bit_count() < n))
        for y in range(1 << n):
            labels = y | p * bit(A, y) | q * bit(B, y)
            if bit(F, y):
                assert any(not s & ~labels for s in ss)
            else:
                assert any(not t & labels for t in ts)
        cross = all(s & t for s in ss for t in ts)
        assert cross == increasing(n, F)
        good += cross
        bad += not cross
    return good, bad


@lru_cache(None)
def covered(m, table, cap, opposite):
    # Return the set of label words with a short witness on the indicated side.
    mask = (1 << m) - 1
    roots = [x for x in range(1 << m) if x.bit_count() <= cap and bit(table, x)]
    return build(m, lambda y: any(not x & (y if opposite else mask ^ y)
                                  for x in roots))


@lru_cache(None)
def rounds(m, V, b, d):
    if d == 0:
        return build(m, lambda y: not bit(V, y ^ ((1 << m) - 1)))
    old = rounds(m, V, b, d - 1)
    return build(m, lambda y: sum(bit(old, y | (1 << i))
                                  for i in range(m)) > b)


def check_banks(m):
    good = bad = 0
    for a in range(m):
        low = build(m, lambda y: y.bit_count() <= a)
        for b in range(m - a):
            d = m - a - b - 1
            for V in tables(m):
                no = covered(m, V, b, True)
                R = rounds(m, V, b, d)
                assert increasing(m, R) and not R & no
                for U in tables(m):
                    yes = covered(m, U, a, False)
                    if yes & no:  # exactly a disjoint pair of short witnesses
                        bad += 1
                        continue
                    good += 1
                    answer = R | (low & U)
                    assert not yes & ~answer and not no & answer
                    assert not yes & ~low & ~R
                    assert increasing(m, answer)
    return good, bad


def port_value(x, q, p, a, U, R):
    """Group each kind of padding, raw ports and each block by weight."""
    _, ones, zeros, *blocks = x
    L = sum(1 << i for i, w in enumerate(blocks) if w == q)
    H = sum(1 << i for i, w in enumerate(blocks) if w)
    top = zeros > 0 or (ones == p and bit(R, H))
    return int(top or (ones == p and bit(U, L) and sum(x) < p + q * (a + 1)))


def check_ports(n, m, a, b, U, V):
    # Each cover of the Boolean cube increments one group by one.
    d = m - 1 - a - b
    q = n + 1
    p, C = n + q * m, q * (a + 1)
    R = rounds(m, V, b, d)
    yes, no = covered(m, U, a, False), covered(m, V, b, True)
    assert not yes & no
    sizes = (n, p, 2 * C) + (q,) * m
    weights = [range(s + 1) for s in sizes]
    values = {x: port_value(x, q, p, a, U, R) for x in product(*weights)}
    words = edges = steps = 0
    for x, value in values.items():
        mult = prod(comb(s, k) for s, k in zip(sizes, x))
        words += mult
        for i, s in enumerate(sizes):
            if x[i] < s:
                nxt = x[:i] + (x[i] + 1,) + x[i + 1:]
                assert value <= values[nxt]
                steps += 1
                edges += mult * (s - x[i])
    r = sum(sizes)
    assert r == 2 * (p + C) and words == 1 << r and edges == r * (1 << (r - 1))
    for raw, y in product(range(n + 1), range(1 << m)):
        code = (raw, p, 0) + tuple(q * bit(y, i) for i in range(m))
        assert bit(yes, y) <= values[code] <= 1 - bit(no, y)
    return r, len(values), steps, words, edges


def controls():
    # A true pair has a common label. Large V supports delay the guarantee.
    for d in range(1, 5):
        m = d + 3
        U = build(m, lambda y: y & 1)
        V = build(m, lambda t: t & 1 or t.bit_count() >= 2)
        assert not covered(m, U, 1, False) & covered(m, V, 1, True)
        assert not bit(rounds(m, V, 1, d - 1), 3)
        assert bit(rounds(m, V, 1, d), 3)
    # P(x) = (x,x,0), f = x. Both short coverage conditions hold with Q = P*.
    # First discard global intersection. A single bit of block 3 breaks totality.
    U = build(3, lambda y: y & 1)
    V = build(3, lambda t: t & 2)
    assert bit(covered(3, U, 1, False), 3) and bit(covered(3, V, 1, True), 0)
    assert bit(U, 1) and bit(V, 2)
    R = rounds(3, V, 1, 0)
    assert [port_value((1, 7, 0, 2, 0, i), 2, 7, 1, U, R)
            for i in (0, 1)] == [1, 0]
    # Restore intersection but omit the extra copy. Flipping only a raw bit fails.
    V = build(3, lambda t: t & 1 or t.bit_count() >= 2)
    assert not covered(3, U, 1, False) & covered(3, V, 1, True)
    R = rounds(3, V, 1, 0)
    assert [port_value((i, 4, 0, 1, 0, 0), 1, 4, 1, U, R)
            for i in (0, 1)] == [1, 0]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require assertions")
    assert [len(tables(n)) for n in range(5)] == [2, 3, 6, 20, 168]
    for n in (3, 4):
        print("flags, r, total, falling", n, *check_flags(n))
    for m in range(1, 5):
        print("banks, m, crossing, disjoint", m, *check_banks(m))
    for n, m, a, b in ((0, 1, 0, 0), (1, 3, 1, 1), (2, 4, 1, 1), (1, 4, 1, 2)):
        U = build(m, lambda y: y & 1)
        V = build(m, lambda t: t & 1 or t.bit_count() > b)
        print("ports, r, profiles, steps, words, edges", *check_ports(n, m, a, b, U, V))
    controls()
    print("Delay and two off-image failures reproduced")
