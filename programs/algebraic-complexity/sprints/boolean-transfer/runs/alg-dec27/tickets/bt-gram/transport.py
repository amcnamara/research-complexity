"""Exact full-pair replays of transport.md. Run with Python 3 from any directory."""

from fractions import Fraction as Q
from itertools import product


def par(x):
    return x.bit_count() % 2


def dot(x, mask):
    return par(x & mask)


def labels(x, columns):
    out = 0
    for i, column in enumerate(columns):
        if x >> i & 1:
            out ^= column
    return out


def prefix(x, y, cols, q):
    """Character rectangles and the unused input increments for one label."""
    a = c = 0
    result = 0
    for i, column in enumerate(cols):
        b = column if x >> i & 1 else 0
        d = column if y >> i & 1 else 0
        if not column:
            result += (x ^ y) >> i & 1
        else:
            for mask in range(1, q):
                for u, v in product(range(2), repeat=2):
                    row = dot(a, mask) == u and dot(b, mask) == v
                    col = dot(c, mask) != u and dot(d, mask) != v
                    result += Q(4 * row * col, q)
        a ^= b
        c ^= d
    assert result == (x ^ y).bit_count() - (a != c)
    return result


def decode(a, masks):
    return sum((sum(map(dot, a, ms)) % 2) << j for j, ms in enumerate(masks))


def one_bit(a, b, masks):
    """Width q_i row terms per label, then four orientations per XOR."""
    result = 0
    x = y = 0
    for s, t, mask in zip(a, b, masks):
        r, c = dot(s, mask), dot(t, mask)
        for u in range(4):
            result += (s == u) * (t != u and dot(u, mask) == c)
        for u, v in product(range(2), repeat=2):
            result += 2 * (x == u and r == v) * (y != u and c != v)
        x ^= r
        y ^= c
    assert result == sum(s != t for s, t in zip(a, b)) - (x != y)
    return result


def ip(x):
    return par((x & 3) & (x >> 2))


def gate_price(x, y):
    """AND, AND, XOR, each grouped into its four row states."""
    def gate(a, b, c, d, op):
        return sum((a == s and b == t) *
                   ((s != c) + (t != d) - (op(s, t) != op(c, d)))
                   for s, t in product(range(2), repeat=2))

    def pairs(w):
        return [(w >> i & 1, w >> (i + 2) & 1) for i in range(2)]

    left, right = pairs(x), pairs(y)
    price = sum(gate(*s, *t, int.__and__) for s, t in zip(left, right))
    price += gate(*(a & b for a, b in left), *(a & b for a, b in right), int.__xor__)
    assert price == (x ^ y).bit_count() - (ip(x) != ip(y))
    return price


def replay(cols, masks, injective):
    n, length = 4, len(cols)
    codes = [tuple(labels(x, c) for c in cols) for x in range(16)]
    assert (len(set(codes)) == 16) == injective
    reps = [decode(a, masks) for a in codes]
    assert all(codes[r] == a for r, a in zip(reps, codes))
    if not injective:
        assert any(codes[x] == codes[y] and ip(x) != ip(y)
                   for x, y in product(range(16), repeat=2))
    cut = 0
    for x, y in product(range(16), repeat=2):
        a, b = codes[x], codes[y]
        h = (x ^ y).bit_count()
        k = Q(sum(s != t for s, t in zip(a, b)), length)
        enc = sum(prefix(x, y, c, 4) for c in cols) / Q(length)
        dec = sum(one_bit(a, b, mask) for mask in masks)
        assert h - k == enc >= 0
        j = (reps[x] ^ reps[y]).bit_count()
        assert length * n * k - j == dec >= 0
        exact = gate_price(reps[x], reps[y])
        if ip(reps[x]) == 1 and ip(reps[y]) == 0:
            cut += 1
            delta = Q(1, n * length)
            append = (dec + exact) * delta
            assert append == k - delta >= 0
            for eps in [1, Q(1, 2), Q(1, 2**80)]:
                base = eps * enc + (1 - eps) * h
                assert base + eps * append == h - eps * delta
    print(f"codes={len(set(codes))}, pairs=256, yes-no={cut}, shift ratio={delta}")


if __name__ == "__main__":
    first = (1, 1, 2, 2)
    replay([first, (1, 2, 1, 3), (3, 2, 2, 1)],
           [(2, 1, 0), (3, 1, 0), (1, 3, 0), (3, 3, 0)], True)
    replay([first, (1, 1, 0, 0)], [(1, 0), (0, 0), (2, 0), (0, 0)], False)
