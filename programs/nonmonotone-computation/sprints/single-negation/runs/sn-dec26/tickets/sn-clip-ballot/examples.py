"""Finite structural checks for group.md, lift.md and lower.md. Run without -O."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("The checks require assertions")

# Three types on a path. For n=k=2 use four cells per type.
# Each port letter E_a(w) omits bit a of the four-bit vector w.
# Any two positions recover w. This smaller alphabet suffices for the toy.
PAIRS = ((0, 1), (1, 2))
TYPES = range(3)
CELLS = range(4)


def encode(a, w):
    low = (1 << a) - 1
    return (w & low) | ((w >> (a + 1)) << a)


def decode(letters, selected, port):
    # Read the first available occurrence of each bit. Unused copies
    # need not agree. Letters are exactly one-hot in this branch.
    out = 0
    for bit in CELLS:
        a = next(j for j in selected if j != bit)
        letter = letters[a].bit_length() - 1
        assert letters[a] == 1 << letter
        pos = port * 3 + bit - int(bit > a)
        out |= ((letter >> pos) & 1) << bit
    return out


def projection(i, x, mask):
    # A cell is a bit mask over 64 possible letters. Only the chosen
    # letter carries the raw bit of x. Index the two ports by edge.
    return tuple(
        (1 << (encode(a, mask[0]) + 8 * encode(a, mask[1])))
        if j == i and (x >> (a // 2)) & 1 else 0
        for j in TYPES for a in CELLS
    )


def join(x, y):
    return tuple(a | b for a, b in zip(x, y))


def evaluate(raw, f, p, stats):
    blocks = [raw[4*i:4*i+4] for i in TYPES]
    cells = [[a for a in CELLS if block[a]] for block in blocks]
    present = tuple(i for i in TYPES if cells[i])
    full = [int(bool(b[0] and b[1])) | (2 * bool(b[2] and b[3])) for b in blocks]
    seen = [int(bool(b[0] or b[1])) | (2 * bool(b[2] or b[3])) for b in blocks]
    high = sum(x.bit_count() for x in raw) >= 2 * p
    small = any(f(x) for x in full)
    low_clip = high or any(f(x) or x.bit_count() >= p for x in full)
    v = (any(x.bit_count() > 1 for x in raw) or len(present) >= 3
         or present == (0, 2) or any(f(x) and x.bit_count() >= p for x in seen))
    before = v
    if not v and present in PAIRS:
        i, j = present
        port = PAIRS.index(present)
        # Evaluate *every* enabled choice even after a failure.
        for left, right in product(combinations(cells[i], 2), combinations(cells[j], 2)):
            value = decode(blocks[i], left, port) ^ decode(blocks[j], right, port)
            a, b = value & 3, value >> 2
            v |= bool(f(a) or f(b) or seen[i] & ~a or seen[j] & ~b)
            stats["enabled"] += 1
    if high and small and not before:
        stats["required"] += 1
        assert v
    upper_clip = high and v
    target = small or upper_clip
    assert low_clip == (target or high)
    assert upper_clip == (target and high)
    assert (upper_clip or (low_clip and not high)) == target
    stats["words"] += 1
    return target


def raw_check():
    stats = Counter()
    for a, b in combinations(CELLS, 2):
        for w in range(16):
            row = [1 << encode(i, w) for i in CELLS]
            assert decode(row, (a, b), 0) == w
    # All nonconstant increasing bits on two coordinates.
    for minterms in ((1,), (2,), (1, 2), (3,)):
        def f(x):
            return any(x & m == m for m in minterms)

        for p in (1, 2):
            for i, x, m1, m2 in product(TYPES, CELLS, range(16), range(16)):
                assert evaluate(projection(i, x, (m1, m2)), f, p, stats) == f(x)
            for shape in range(1 << 12):
                # Every occupancy shape. Deliberately unrelated letters,
                # and a second run allowing two raw bits in a cell.
                row = tuple(1 << ((shape + 13 * i) % 64) if (shape >> i) & 1 else 0
                            for i in range(12))
                evaluate(row, f, p, stats)
                i = shape % 12
                multi = list(row)
                multi[i] |= 3
                evaluate(multi, f, p, stats)
    assert stats["required"] > 0
    print("clip checks", dict(stats))


def coupling_check():
    stats = Counter()
    left, right, both = Counter(), Counter(), Counter()
    # The two maximal rejections of AND are both high at split 1.
    for x, y, z in product((1, 2), repeat=3):
        translated = Counter()
        for r, s in product(range(16), repeat=2):
            u = r ^ (x | y << 2)
            v = s ^ (y | z << 2)
            a = projection(0, x, (r, 0))
            b = projection(1, y, (u, s))
            c = projection(2, z, (0, v))
            for row in (join(a, b), join(b, c)):
                assert not evaluate(row, lambda w: w == 3, 1, stats)
            translated[u, s] += 1
            left[a] += 1
            right[c] += 1
            both[a, c] += 1
        assert len(translated) == 256 and max(translated.values()) == 1
    total = sum(both.values())
    for a, c in product(left, right):
        assert both[a, c] * total == left[a] * right[c]
    assert stats["enabled"] == 2 * total
    print("path draws", total, "endpoint pairs", len(both), "joins", stats["enabled"])


def group_check():
    # Five-bit words, p=2, b=3, g is bit 4. The masks remove at most one bit.
    def f(x):
        return bool(x & 16) or x.bit_count() > 3

    def h(x):
        return x.bit_count() >= 2

    def upper(x):
        return h(x) and f(x)

    @lru_cache(None)
    def test(x, z):
        return all(f(x | (z & ~s)) for s in (0, 1, 2, 4, 8, 16))

    for x, y, z in product(range(32), repeat=3):
        if f(x) and h(z):
            assert test(x, z)
        if h(x) and h(y) and h(z) and not (f(x | y) or f(z | y)):
            assert not test(x, z)
    assert upper(5 | 10) and not test(5, 10)  # common neighbor 3

    # Two adjacent atoms with d=2 and no padding. Order a private pair
    # before the four outgoing crosses in each group.
    edges = []
    for i, j in ((0, 4), (4, 0)):
        edges.extend([(i, i+1), (i+2, i+3)])
        edges.extend(product((i, i+2), (j+1, j+3)))

    @lru_cache(None)
    def counts(meets):
        high = tuple(h(x) for x in meets)
        candidate = tuple(h(x) or f(x) for x in meets)
        switch = any(candidate[i] and high[j] and test(meets[i], meets[j])
                     for i, j in ((0, 1), (1, 0)))

        def count(flags):
            return int(any(flags)) + int(switch and flags[0] and flags[1])

        return count(candidate), count(high)

    no_override = mixed = 0
    for row in product((0, 16, 3, 5, 10), repeat=8):
        if any(upper(row[i] | row[j]) for i, j in edges):
            continue
        no_override += 1
        meets = tuple(row[i] & row[j] for i, j in edges)
        c0, d0 = counts(meets[:6])
        c1, d1 = counts(meets[6:])
        c, d = c0 + c1, d0 + d1
        assert d <= 2  # induced matching number
        if d and any(map(f, meets)):
            mixed += 1
        # Two successive splits on the high count.
        base = 2 * int(d >= 2)
        leaf = base + int(d >= base + 1)
        assert (c >= leaf + 1) == any(map(f, meets))
    assert mixed > 0
    print("group settings", 5**8, "override off", no_override, "mixed", mixed)


if __name__ == "__main__":
    raw_check()
    coupling_check()
    group_check()
