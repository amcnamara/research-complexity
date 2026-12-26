"""Small exact tests for one monotone block. Each bit of a mask is one row."""


def expansion(table, bits):
    rows = 1 << bits
    ones = (1 << rows) - 1
    inputs = [sum(1 << x for x in range(rows) if x & (1 << i)) for i in range(bits)]

    def visit(k, start):
        if not k:
            return (ones if table & (1 << start) else 0), 0
        lo, left = visit(k - 1, start)
        hi, right = visit(k - 1, start + (1 << (k - 1)))
        return lo | (inputs[k - 1] & hi), left + right + 2

    return visit(bits, 0)


def small_cubes():
    for b, expected in enumerate((2, 3, 6, 20, 168)):
        rows = range(1 << b)
        edges = [(x, x | (1 << i)) for x in rows for i in range(b) if not x & (1 << i)]
        count = 0
        for table in range(1 << len(rows)):
            increasing = all(not (table >> x & 1) or (table >> y & 1) for x, y in edges)
            output, gates = expansion(table, b)
            assert (output == table) == increasing
            assert gates == 2 * (len(rows) - 1)
            count += increasing
        assert count == expected
        print(b, count, "increasing tables")


def packing():
    # For 2^C = r/s, the exact q test is n^(r * 2^q) >= 2^(s * n).
    cases = 0
    for n in range(2, 513):
        for r, s in ((1, 4), (1, 2), (3, 4), (1, 1), (3, 2), (2, 1)):
            q = 0
            while n ** (r << q) < 1 << (s * n):
                q += 1
            b = n >> q
            d = (r + s - 1) // s
            assert (b << q) <= n < ((b + 1) << q)
            assert (1 << n) <= n ** (d << q)
            assert (1 << (b * s)) <= n**r
            assert (1 << b) <= n**d
            cases += 1
    print(cases, "extremal packings")


if __name__ == "__main__":
    small_cubes()
    packing()
    # n = 256, C = 0, q = 5, b = 8. All four-subsets are minimal positives.
    threshold = sum(1 << x for x in range(256) if x.bit_count() >= 4)
    assert expansion(threshold, 8) == (threshold, 510)
    print("8-bit threshold verified on all 256 rows, 510 gates")
