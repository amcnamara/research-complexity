"""Finite controls for the one-output price review, with no gate search."""
from itertools import product


def pair(a, b):
    """Combine two scores. Their low bits give the outputs."""
    return 2 * (a // 2 + b // 2) + ((a | b) & 1)


def coarse_cuts():
    # Include both constants and all 166 nonconstant increasing functions.
    words = range(16)
    covers = [(x, x | (1 << i)) for x in words for i in range(4) if not (x >> i) & 1]
    functions = cuts = 0
    for table in range(1 << 16):
        if any(((table >> x) & 1) > ((table >> y) & 1) for x, y in covers):
            continue
        functions += 1
        for d in (1, 2, 3):
            radix = 1 << d
            width = 1
            while width <= 4:
                for j in range(1 + 4 // (width * radix)):
                    # Truth on the coarse band, with constants on either side.
                    values = []
                    for x in words:
                        idx = x.bit_count() // width
                        bit = (table >> x) & 1
                        fine = 2 * idx + bit
                        lower = 2 * j * radix
                        count = sum(fine >= i for i in range(lower + 1, lower + 2 * radix))
                        expected = (2 * (idx // radix) + bit >= 2 * j + 1)
                        assert (count & 1) == expected
                        values.append(expected)
                    assert all(values[x] <= values[y] for x, y in covers)
                    cuts += 1
                width *= radix
    assert functions == 168
    print(functions, "increasing tables,", cuts, "odd cuts")


def composition():
    # Compare direct aggregation with nested pairwise aggregation.
    tests = 0
    for a, b, c in product(range(32), repeat=3):
        ans = 2 * (a // 2 + b // 2 + c // 2) + ((a | b | c) & 1)
        assert pair(pair(a, b), c) == pair(a, pair(b, c)) == ans
        assert pair(a, b) <= min(pair(a + 1, b), pair(a, b + 1))
        tests += 1
    print(tests, "score triples")


def rotations(r, shift):
    # On consecutive descending pairs use 10, then 00, then 11.
    table = [0]
    for i in range(r):
        table.extend(((1, 0), (0, 0), (1, 1))[(i + shift) % 3])
    table.append(1)
    return table


def sample_margin():
    tests = positions = 0
    for p, d in product(range(8), range(1, 7)):
        q = (1 << p) - 1
        m = 3 * q + 1
        limit = (1 << (p + d)) - 1
        assert (q + 1) * ((1 << d) - 1) <= limit
        r = m * ((1 << d) - 1)
        tables = [rotations(r, h) for h in range(3)]
        for table in tables:
            assert sum(x > y for x, y in zip(table, table[1:])) <= limit
        for i, bits in enumerate(zip(*tables)):
            assert sum(bit == i % 2 for bit in bits) >= 2
            positions += 1
        for u in (1, 2, 19):
            trials = 9 * m * u
            bad = (9 * q + 4) * u
            assert 3 * bad == trials + 3 * u
            assert m * (trials - 2 * bad) - q * trials == m * u
            # With one fewer block even the exact 1/3 error can tie.
            assert (m - 1) * (trials // 3) == q * trials
        tests += 1
    print(tests, "budgets,", positions, "score positions")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    coarse_cuts()
    composition()
    sample_margin()
