"""Finite structural checks for the counting argument, without constructing a protocol."""

from itertools import product
from math import comb


def column_tests():
    """All parent and child column sets on a common three-element universe."""
    seen = set()
    cases = 0
    for parent, left, right in product(range(8), repeat=3):
        bits = []
        for a, b in product((False, True), repeat=2):
            by_column = all(
                not parent & cell or (a and left & cell) or (b and right & cell)
                for cell in (1, 2, 4)
            )
            covered = (left if a else 0) | (right if b else 0)
            assert by_column == (parent & ~covered == 0)
            bits.append(by_column)
            cases += 1
        seen.add(tuple(bits))
    # The upper bound of sixteen records allows all truth tables.
    assert seen == {
        (False, False, False, False),
        (False, False, False, True),
        (False, False, True, True),
        (False, True, False, True),
        (False, True, True, True),
        (True, True, True, True),
    }
    return cases, len(seen)


def terminal_boxes():
    """Two coordinates, two addresses each, all signs and all Bob subsets."""
    rows = list(product(range(2), repeat=2))
    tables = list(product(range(2), repeat=4))
    whole = (1 << len(tables)) - 1
    cases = 0
    # A two-bit mask specifies the falsifying values at a position.
    # Zero is contradictory, three means absent.
    for masks in product(range(4), repeat=2):
        allow = [
            [sum(1 << j for j, y in enumerate(tables)
                 if masks[i] & (1 << y[2*i+a])) for a in range(2)]
            for i in range(2)
        ]
        row_allow = [
            sum(1 << j for j, y in enumerate(tables)
                if all(masks[i] & (1 << y[2*i+x[i]]) for i in range(2)))
            for x in rows
        ]
        for chosen in range(whole + 1):
            box = [[chosen & ~col == 0 for col in line] for line in allow]
            for (a, b), valid in zip(rows, row_allow):
                assert (chosen & ~valid == 0) == (box[0][a] and box[1][b])
                cases += 1
    return cases


def shifts():
    """Non-involutive shifts matter. Swapping the sign fails when m = 3."""
    m = 3
    rows = list(product(range(m), repeat=2))
    cases = wrong_sign = 0
    for x, h, y in product(rows, rows, product(range(2), repeat=2*m)):
        shifted = tuple((a - z) % m for a, z in zip(x, h))
        table = tuple(y[i*m + (a + h[i]) % m] for i in range(2) for a in range(m))
        wrong = tuple(y[i*m + (a - h[i]) % m] for i in range(2) for a in range(m))
        expected = tuple(y[i*m + x[i]] for i in range(2))
        assert expected == tuple(table[i*m + shifted[i]] for i in range(2))
        wrong_sign += expected != tuple(wrong[i*m + shifted[i]] for i in range(2))
        cases += 1
    assert wrong_sign
    return cases, wrong_sign


def erasures():
    """Exact fair-binomial tail and the loss on discarding the second list."""
    # (2 / 3^(3/4))^8 < 1/2.
    assert 2**9 < 3**6
    for blocks in range(1, 11):
        u = 64 * blocks
        tail = sum(comb(u, j) for j in range(3*u//4, u+1))
        assert tail * 2**(u//8) <= 2**u
        for v in range(u+1):
            assert 7*(u+v) - 8*v >= 6*u
    return blocks


if __name__ == "__main__":
    print("Column tests and distinct tables", *column_tests())
    print("Terminal tests", terminal_boxes())
    print("Shifts and opposite-sign failures", *shifts())
    print("Erasure budgets", erasures())
