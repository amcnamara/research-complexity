"""Deterministic small checks for the masked product and integer layout.

Only the local permutation choices and the size arithmetic are tested.
No matching solver, search for graphs, or large blow-up tables are needed.
"""

from collections import Counter
from itertools import product


def turn(n, v, c):
    """Four forward shears and four inverse shears, with indices 0 through 7."""
    x, y = divmod(v, n)
    step = -1 if c & 4 else 1
    if c & 2:
        y = (y + step * (x + c % 2)) % n
    else:
        x = (x + step * (y + c % 2)) % n
    return n * x + y


def data_turn(v, letter):
    return turn(2, v, letter & 7) if letter & 8 else v


def rotate(point, frozen):
    x, y, u = point
    a, b = divmod(u, 16)
    if not ((frozen & 1 and a & 8) or (frozen & 2 and b & 8)):
        x, y = data_turn(x, a), data_turn(y, b)
    return x, y, u ^ 0x44


def visible(point, frozen):
    x, y, u = point
    return None if frozen & 1 else x, None if frozen & 2 else y, u


def check_steps(counts):
    points = list(product(range(4), range(4), range(256)))
    port = [[turn(16, u, i) for u in range(256)] for i in range(8)]
    for i, a in enumerate(port):
        assert all(port[i ^ 4][a[u]] == u for u in range(256))
    for frozen in range(4):
        rot = {v: rotate(v, frozen) for v in points}
        for v, dst in rot.items():
            assert rot[dst] == v
            assert dst in (rotate(v, 0), (*v[:2], v[2] ^ 0x44))
            assert all(v[j] == dst[j] for j in range(2) if frozen >> j & 1)
        # Count every letter separately, even when endpoints coincide.
        for x, y in product(range(4), repeat=2):
            table = Counter(rot[x, y, u][:2] for u in range(256))
            xs = [x] if frozen & 1 else [data_turn(x, i) for i in range(16)]
            ys = [y] if frozen & 2 else [data_turn(y, i) for i in range(16)]
            allowed = 256 >> frozen.bit_count()
            expected = Counter(product(xs, ys))
            factor = allowed // (len(xs) * len(ys))
            expected = Counter({k: v * factor for k, v in expected.items()})
            expected[x, y] += 256 - allowed
            assert expected == table
            counts["tensor_rows"] += 1
        for first, last in product(port, repeat=2):
            seen = set()
            rule = {}
            for x, y, u in points:
                p, q, w = rot[x, y, first[u]]
                dst = p, q, last[w]
                seen.add(dst)
                key = visible((x, y, u), frozen)
                assert rule.setdefault(key, visible(dst, frozen)) == visible(dst, frozen)
            assert len(seen) == len(points)
            assert len(rule) * 4 ** frozen.bit_count() == len(points)
            counts["permutations"] += 1
            counts["transitions"] += len(points)


def layout(r, p):
    R = 2 ** r
    B = 2
    assert 4 * r * B ** R <= p
    while 4 * r * (2 * B) ** R <= p:
        B *= 2
    digits = []
    weight = 0
    places = 1
    J = 1
    for i in range(1, r + 1):
        radix = B ** (2 ** (r - i))
        assert places * radix ** 2 == B ** R
        digits.append((radix, places))
        weight += radix * (radix - 1) // 2 * places
        J += radix - 1
        places *= radix
    assert places == B ** (R - 1)
    assert weight + 2 * J < p
    return digits, places


def check_layout(counts):
    for r in (1, 2, 3, 4):
        R = 2 ** r
        lo = 4 * r * 2 ** R
        for M in (lo, 2 * lo - 1, 2 * lo, 31 * lo, 127 * lo + 1):
            p, segments = M, 0
            while p >= lo:
                digits, width = layout(r, p)
                segments += 1
                assert 0 < width < p
                assert width ** R * lo ** (R - 1) >= p ** (R - 1)
                for f in {0, 1, width // 2, width - 1}:
                    value = 0
                    frozen = 0
                    for radix, place in digits:
                        d = (f // place) % radix
                        if d:
                            frozen += 1
                            value += d * place
                    assert frozen <= r and value == f
                    assert (M - p) + value + (p - f) == M
                    counts["freezes"] += 1
                counts["windows"] += 1
                p -= width
            assert segments ** R <= (R * lo) ** R * M
            counts["layouts"] += 1
    for q in range(257):
        Q = 2 ** q
        b = 6 * (Q - 1) + 1
        i = ((b - 1).bit_length() + 1) // 2
        assert Q <= b <= 4 ** i < 4 * b <= 24 * Q
        if i:
            assert 4 ** (i - 1) < b
        counts["budgets"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    tally = Counter()
    check_steps(tally)
    check_layout(tally)
    print(dict(tally))
