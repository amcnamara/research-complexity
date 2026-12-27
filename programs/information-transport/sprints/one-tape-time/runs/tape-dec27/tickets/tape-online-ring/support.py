"""Finite checks for receipt.md. No circuit membership tests."""
from itertools import product
from math import isqrt


def ceil_div(a, b):
    return -(-a // b)


def placement():
    """All names for the column tests fit, even with unused codes."""
    layouts = bits = 0
    for rows, groups, width in product((1, 2, 4, 8, 16), range(1, 12), range(2, 24, 2)):
        low_bits = (groups * (width // 2) - 1).bit_length()
        for spare in range(4):
            half = rows << (low_bits + spare)
            w = rows * groups * (width // 2)
            for side in range(2):
                seen = set()
                for i, block, bit in product(range(rows), range(groups), range(width // 2)):
                    # Leading side, unused zero bits, low column bits, row bits.
                    column = block * (width // 2) + bit
                    addr = side * half + column * rows + i
                    assert addr not in seen
                    seen.add(addr)
                    decoded_side, rest = divmod(addr, half)
                    decoded_column, decoded_row = divmod(rest, rows)
                    assert (decoded_side, decoded_row) == (side, i)
                    assert decoded_column < (1 << low_bits)
                    assert divmod(decoded_column, width // 2) == (block, bit)
                assert seen == set(range(side * half, side * half + w))
                bits += len(seen)
            layouts += 1
    return layouts, bits


def rectangle_test():
    """Two arbitrary binary relations. Permit correlated pairs on either side."""
    def subsets(universe):
        return [frozenset(item for pos, item in enumerate(universe) if mask >> pos & 1)
                for mask in range(1, 1 << len(universe))]

    singles = subsets((0, 1))
    pairs = subsets(list(product((0, 1), repeat=2)))
    largest = {rel: max(len(x) * len(y) for x, y in product(singles, repeat=2)
                        if set(product(x, y)) <= rel) for rel in pairs}
    tests = allowed = 0
    for first, second in product(pairs, repeat=2):
        peak = 0
        for x, y in product(pairs, repeat=2):
            tests += 1
            if not all((a, c) in first and (b, d) in second
                       for (a, b), (c, d) in product(x, y)):
                continue
            px = [set(t[i] for t in x) for i in range(2)]
            py = [set(t[i] for t in y) for i in range(2)]
            for i, rel in enumerate((first, second)):
                assert set(product(px[i], py[i])) <= rel
                assert len(px[i]) * len(py[i]) <= largest[rel]
            assert len(x) * len(y) <= len(px[0]) * len(py[0]) * len(px[1]) * len(py[1])
            peak = max(peak, len(x) * len(y))
            allowed += 1
        assert peak == largest[first] * largest[second]
    return tests, allowed


def packing():
    """Use exact large powers to check ceilings and the physical scale."""
    cases = 0
    for unit, a, v in product((64, 127, 256, 509, 1024), range(1, 8), range(1, 8)):
        # n=2^(64*unit), alpha=a/8, nu=v/8. No roundoff in the powers.
        n = 1 << (64 * unit)
        slots = 1 << (8 * unit * a)
        m = 8 * unit * (8 - a)
        length = 1 << m
        h = m * v // 8
        s = 1 << h
        ell = h.bit_length()
        jump = 6 * (isqrt(h * ell - 1) + 1)
        width = 2 * ceil_div(h + jump, 2)
        rows = 1 << (h - 3 * ell)
        groups = ceil_div(s * (h + ell), rows * width)
        free = rows * groups * width
        w = free // 2
        cycles = n // (64 * slots * w)
        calls = cycles * slots
        assert slots * length == n and length ** v == s ** 8
        assert s * (h + ell) <= free < s * (h + ell) + rows * width
        assert free == 2 * w <= length and cycles > 0
        assert calls * w <= n // 64 < (calls + slots) * w
        assert 2 + calls * w < n // 8 and n // 2 + calls * w < n
        assert calls * length == cycles * n
        assert (calls * length * 32 * h) <= 1 << (unit * (64 + (8 - a) * (8 - v)))
        cases += 1
    return cases


if __name__ == "__main__":
    print("layouts, occupied addresses", placement())
    print("products, safe products", rectangle_test())
    print("power schedules", packing())
