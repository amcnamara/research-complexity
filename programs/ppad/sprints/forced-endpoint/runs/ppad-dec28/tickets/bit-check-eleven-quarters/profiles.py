"""Independent local truth tables for the five printed steps.

Count all reciprocal pairs for each fixed clock and group of coordinates.
The comparisons use the whole ordered pair, including shared vertices.
No endpoint search or circuit search.
"""

from itertools import product
from operator import and_, or_


def clock(p):
    return (int(p == 5), *(int(p >= j) for j in range(1, 6)))


def clocks():
    edges = set()
    for tail in product(range(2), repeat=6):
        _, a, b, c, d, _ = tail
        head = (d, 1, a, b & a, c & b, d & c)
        if (0, *head[2:], 0) == tail:
            edges.add((tail, head))
    assert edges == {(clock(p), clock(p+1)) for p in range(5)}
    return len(edges)


def early_profile(p, k):
    guard = tuple(bit for sign in range(2)
                  for bit in (int(p >= 3), int(p >= 2), (p >= 3) & (k ^ sign), 0))
    return ((p >= 1) & k, (p >= 3) & k, (p >= 2) & k, *guard)


def early():
    # One selected digit of block 1, a copy from block 2, E and both guards.
    count = 0
    for p, k in product(range(5), range(2)):
        _, a, b, *_ = clock(p)
        _, _, B, _, D, _ = clock(p+1)
        edges = set()
        for tail in product(range(2), repeat=11):
            f, _, e, *guards = tail
            F, G, E = k, b & e, f
            head, back = [F, G, E], [B & k, D & E, G]
            for sign in range(2):
                _, v, _, u = guards[4*sign:4*sign+4]
                A, V, H, U = b & (1-u), a, v & (e ^ sign), 0
                head.extend((A, V, H, U))
                back.extend((D, A, D & (E ^ sign), H & (1-(E ^ sign))))
            if tuple(back) == tail:
                edges.add((tail, tuple(head)))
            count += 1
        assert edges == {(early_profile(p, k), early_profile(p+1, k))}
    return count


def late_profile(p, x, y, z, t, combine):
    # The data bit is determined already at the fourth head.
    return (combine(x, y) & (p >= 4), x & (p >= 3), y & (p >= 3),
            z & (p == 5), t & (p == 5), int(p == 5), int(p == 5),
            int(p >= 4), 0, 0)


def late():
    # At fixed K only the four offset contributions at K can be exposed.
    # Allow two values per side even under OR (one would usually be zero).
    count = edges_seen = 0
    for p in range(5):
        _, _, b, c, d, _ = clock(p)
        D = clock(p+1)[4]
        for x, y, z, t in product(range(2), repeat=4):
            for op, other in product((and_, or_), repeat=2):
                edges = set()
                for tail in product(range(2), repeat=10):
                    data, i, j, _, _, h, _, u, _, v = tail
                    X, Y, Z, T = b & x, b & y, d & z, d & t
                    data_h = op(i, j)
                    H, W, U, G, V = d & (1-h), d & (1-v), c, u & (1-data), 0
                    head = (data_h, X, Y, Z, T, H, W, U, G, V)
                    back = (other(Z, T), D & x, D & y, 0, 0,
                            H & (1-data_h), 0, W, 0, G)
                    if back == tail:
                        edges.add((tail, head))
                    count += 1
                edge = tuple(late_profile(q, x, y, z, t, op) for q in (p, p+1))
                allowed = p < 4 or (op(x, y) and other(z, t))
                assert edges == ({edge} if allowed else set())
                edges_seen += len(edges)
    return count, edges_seen


def limits():
    # Include both logarithm jumps, including long stretches at the clamp.
    widths = set(range(64, 16386))
    for ell in range(7, 4098):
        w = 1 << (ell-1)
        widths.update((w-1, w, w+1, 2*w-1))
    widths.discard(63)
    for m in sorted(widths):
        ell = m.bit_length()
        j = (ell-1).bit_length()
        assert (1 << (j-1)) < ell <= (1 << j)
        r = max(1, ell-j-4)
        d = 1 << r
        base = (24//d+1)*d
        rows = m-24-8*d
        assert 25 <= base <= 24+d and base+8*d-1 <= m and rows >= 3
        assert r == 1 or 8*d*ell <= m
        n, length = 2*r*rows, 2*m*(6+2*ell)
        assert length-2*n == 4*(m*(ell-r+3)+r*(24+8*d))
        price = 11*n//2-4*r-2
        assert 3*(2*n-1) >= price
        if m == 64:
            assert (ell, r, n, price) == (7, 1, 48, 258)
    return len(widths)


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    print("clock edges", clocks(), "early tails", early())
    print("late tails and surviving pairs", late(), "widths", limits())
