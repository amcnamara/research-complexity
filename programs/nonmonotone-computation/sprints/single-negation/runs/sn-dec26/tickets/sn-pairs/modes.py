"""Replay the mode substitution on a forced miss, with and without an exterior."""
from itertools import product

from checks import Positive, decide, profile, threshold


def small_source(exterior):
    # 4+4 raw coordinates, 8 probe bits, optional main tag.
    c = Positive(16 + int(exterior))
    x, y = list(range(2, 6)), list(range(6, 10))
    p = list(range(10, 18))
    L, R = [c.add("&", threshold(c, vals, 2), 1) for vals in (x, y)]
    join = c.add("&", L, R)
    main = c.add("&", join, 18) if exterior else join
    root = c.fold("|", [main] + [c.add("&", L if i < 4 else R, v)
                                 for i, v in enumerate(p)])

    def keep(word):
        x, y = word & 15, word >> 4 & 15
        if (not exterior or word >> 16 & 1) and (x & y).bit_count() >= 2:
            return False
        for i in range(8):
            if word >> (8+i) & 1 and ((x if i < 4 else y) & ~(1 << (i % 4))).bit_count() >= 2:
                return False
        return True

    counts = profile(c, root, keep)
    assert counts[L] == counts[R] == (6, 4, 0) and counts[join] == (1, 1, 1)
    assert decide(c, counts, 4)[0] == 1
    return c, root, keep, L, R, join


def lift(exterior):
    src, root, keep, L, R, join = small_source(exterior)
    n = src.n
    mask = (1 << n)-1
    # x, a, u, v, o_0, o_1, z_0, z_1. The graph has one edge.
    c = Positive(2*n+6)
    x = list(range(2, n+2))
    a = list(range(n+2, 2*n+2))
    u, v, o0, o1, z0, z1 = range(2*n+2, 2*n+8)
    p = c.add("&", c.add("|", o0, z0), c.add("|", o1, z1))
    q = c.add("&", o0, o1)
    m0 = c.fold("&", [p, c.fold("&", a), u])
    m1 = c.add("&", q, v)
    wire = {0: 0, 1: c.add("|", m0, m1)}
    for i, ai in zip(x, a):
        wire[i] = c.add("|", c.add("&", m0, i), c.add("&", m1, c.add("|", i, ai)))
    for gate, (op, i, j) in src.gates.items():
        wire[gate] = c.add(op, wire[i], wire[j])

    def accept(word):
        vals = word & mask
        if (word >> (2*n+1)) & 7 == 7:
            vals |= word >> n & mask
        return keep(vals)

    counts = profile(c, wire[root], accept)
    assert counts[wire[L]] == counts[wire[R]] == (12, 8, 0)
    target = 2 if exterior else 1
    assert counts[wire[join]] == ((2, 2, 2) if exterior else (1, 1, 1))
    assert all(cc <= 8 and miss == (target if g == wire[join] else 0)
               for g, (_, cc, miss) in counts.items())
    assert decide(c, counts, 8)[0] == target
    print("exterior", exterior, "children", counts[wire[L]], "product", counts[wire[join]])


def full_cube():
    # Exhaust the two-vertex graph on the smaller unequal-index seed.
    def f(x):
        return any((x >> i) & (x >> (3+j)) & 1 for i in range(3)
                   for j in range(3) if i != j)

    def guard(x):
        return bool(x & (x >> 3) & 7)

    def H(x, z):
        return bool(x & 7 and x >> 3 and (z or f(x)))

    words = 0
    for x, a, u, v, o, z in product(range(64), range(64), range(2),
                                   range(2), range(4), range(4)):
        p, q = o | z == 3, o == 3
        m0, m1 = u and p and a == 63, v and q
        S = m0 or m1
        bits = (x if m0 else 0) | (x | a if m1 else 0)
        signal = S and not guard(x | (a if m1 else 0))
        value = H(bits, signal)
        assert value == (S and f(x | (a if m1 else 0)))
        if u == v:
            assert value == (u and (q or p and a == 63) and f(x | (a if q else 0)))
        words += 1
    print("unrestricted words", words, "tied words", words//2)


if __name__ == "__main__":
    full_cube()
    for outside in (False, True):
        lift(outside)
