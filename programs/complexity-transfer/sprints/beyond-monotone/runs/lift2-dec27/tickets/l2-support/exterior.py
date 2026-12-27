"""Check the common port clamp with two disconnected exterior components.

For each odd charge and each address on fixed edges, bit masks evaluate all
eight raw rows and 64 raw columns on the surviving triangle.
"""
from itertools import product

CORE = ((0, 1), (1, 2), (2, 0))
FIXED = ((3, 4), (0, 3), (1, 3), (4, 2), (5, 6), (2, 5), (6, 1), (6, 0))
INC = [[i for i, pair in enumerate(CORE + FIXED) if v in pair] for v in range(7)]
ALL_ROWS = (1 << 8) - 1
ALL_COLS = (1 << 64) - 1
ROW = [sum(1 << a for a in range(8) if (a >> i) & 1) for i in range(3)]
COL = [sum(1 << b for b in range(64) if (b >> i) & 1) for i in range(6)]


def check():
    assignments = 0
    for charge in product((0, 1), repeat=7):
        if sum(charge) % 2 == 0:
            continue
        a, b, c, d, e, f, g = charge
        fixed = (e, d ^ e, 0, 0, g, f ^ g, 0, 0)
        reduced = (a ^ d ^ e, b, c ^ f ^ g)
        assert sum(reduced) % 2
        for addresses in product((0, 1), repeat=len(FIXED)):
            for v, edges in enumerate(INC):
                outside = [i - 3 for i in edges if i >= 3]
                core = [i for i in edges if i < 3]
                seen = set()
                for tuple_bits in product((0, 1), repeat=len(edges)):
                    row = ALL_ROWS
                    err = ALL_COLS if charge[v] else 0
                    for i, bit in zip(edges, tuple_bits):
                        if i < 3:
                            row &= ROW[i] if bit else ALL_ROWS ^ ROW[i]
                            err ^= COL[2 * i + bit]
                        else:
                            if addresses[i - 3] != bit:
                                row = 0
                            if fixed[i - 3]:
                                err ^= ALL_COLS
                    match = tuple_bits[len(core):] == tuple(addresses[j] for j in outside)
                    if v >= 3:
                        # Every word between the singleton and all ones works.
                        assert row == (ALL_ROWS if match else 0) and err == 0
                    elif not match:
                        assert row == 0  # The positive image permits a zero here.
                    else:
                        bits = tuple_bits[:len(core)]
                        seen.add(bits)
                        raw_row = sum(1 << x for x in range(8)
                                      if tuple((x >> i) & 1 for i in core) == bits)
                        raw_error = (ALL_COLS if reduced[v] else 0)
                        for i, bit in zip(core, bits):
                            raw_error ^= COL[2 * i + bit]
                        assert row == raw_row and err == raw_error
                if v < 3:
                    assert len(seen) == 1 << len(core)
            assignments += 1
    # Two exterior singletons require contradictory addresses on edge 34.
    domain = list(product((0, 1), repeat=len(FIXED)))
    first = {x for x in domain if tuple(x[i-3] for i in INC[3]) == (0, 0, 0)}
    second = {x for x in domain if tuple(x[i-3] for i in INC[4]) == (1, 0)}
    assert first and second and first.isdisjoint(second)
    print("Odd-charge and exterior address choices", assignments)
    print("Covered full products including residual input pairs", 8 * 64 * assignments)


if __name__ == "__main__":
    check()
