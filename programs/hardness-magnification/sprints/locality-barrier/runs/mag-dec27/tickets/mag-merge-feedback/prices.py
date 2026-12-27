"""Exercise ordinary mask charges and the fixed-reply counting lemma."""
from collections import Counter
from itertools import product


def add(a, b, width):
    """Two equal-width nonnegative counters. Return sum and number of gates."""
    value = gates = carry = 0
    for i in range(width):
        x, y = (a >> i) & 1, (b >> i) & 1
        g = x & y
        p = (x | y) & (1 - g)
        gates += 4
        if i == 0:
            bit, carry = p, g
        else:
            h = p & carry
            bit = (p | carry) & (1 - h)
            carry = g | h
            gates += 5
        value |= bit << i
    assert gates == 9 * width - 5
    return value | (carry << width), gates


def small(x, d, threshold):
    level = [(x >> i) & 1 for i in range(1 << d)]
    gates = 0
    for width in range(1, d + 1):
        higher = []
        for index in range(0, len(level), 2):
            z, cost = add(level[index], level[index + 1], width)
            gates += cost
            higher.append(z)
        level = higher
    assert level == [x.bit_count()]
    assert gates == 13 * (1 << d) - 9 * d - 13
    le = 1
    for i in range(d + 1):
        inv = 1 - ((level[0] >> i) & 1)
        le = (inv | le) if (threshold >> i) & 1 else (inv & le)
    return le


def counts():
    tests = 0
    for d in (1, 2, 3):
        b = 1 << d
        for x in range(1 << b):
            for threshold in range(b + 1):
                selected = small(x, d, threshold)
                assert selected == int(x.bit_count() <= threshold)
                for flag in (0, 1):
                    keep = 1 - (flag & selected)
                    masked = sum((((x >> i) & 1) & keep) << i for i in range(b))
                    assert masked == (0 if flag and selected else x)
                    tests += 1
    print("counter, comparison and mask cases", tests)


def reply_count():
    # The block sends its high bit, receives one bit depending on that bit
    # and the outside word, then sends its second message. Test agreement
    # pointwise for equality, which has an isolating column at every row.
    patterns = list(range(4))
    cells = list(product(patterns, repeat=2))
    totals = Counter()
    for reverse in product((0, 1), repeat=8):
        for forward in product((0, 1), repeat=8):
            totals["tested"] += 1
            outputs = {}
            for x, z in cells:
                first = x >> 1
                reply = reverse[4 * first + z]
                last = forward[2 * x + reply]
                if outputs.setdefault((z, first, reply, last), x == z) != (x == z):
                    break
            else:
                totals["valid"] += 1
                if reverse[:4] != reverse[4:]:
                    totals["interactive"] += 1
                for reply in range(2):
                    rows = [x for x in patterns if reverse[4 * (x >> 1) + x] == reply]
                    sent = [(x >> 1, forward[2 * x + reply]) for x in patterns]
                    for x in rows:
                        assert sent.count(sent[x]) == 1
                    assert len(rows) <= len(set(sent))
                    totals["fixed reply"] += 1
                    if len(set(sent)) < len(patterns):
                        totals["not injective"] += 1
    assert totals["interactive"] and totals["not injective"]
    print("interactive tables", dict(totals))


def tree_counts():
    # Asymptotic examples with explicit arity, constant header allowance,
    # number of projection nodes and extra reply nodes. No truth tables built.
    tests = 0
    for n in range(80, 2049, 19):
        size = 1 << n
        s = n * n
        w = s * s.bit_length()
        a = 1 << (s.bit_length() - 1)
        packed = 1 << ((a * w).bit_length() - 1)
        for b in (packed, 1 << ((n + 1) // 2)):
            base = min(packed, b)
            count = inside = size // base
            depth = 1
            while count > 1:
                count = (count + a - 1) // a
                inside += count
                depth += 1
            assert inside <= 2 * (size // base)
            outside = size - b
            extra, count = 0, outside
            while count > 1:
                count = (count + base - 1) // base
                extra += count
            assert extra <= 3 * (size // base)
            assert w * inside + extra + 2 + w <= 10 * size // s
            assert depth <= 2 + n // (a.bit_length() - 1)
            tests += 1
    print("packed and half-depth size checks", tests)


if __name__ == "__main__":
    counts()
    reply_count()
    tree_counts()
