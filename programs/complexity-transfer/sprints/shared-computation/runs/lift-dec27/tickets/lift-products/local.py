"""Check the two-sided degree-two replacement and a failure beyond its premise."""
from itertools import product


def good(a, b):
    return (a & b).bit_count() == 1


def original(a, b):
    return ((a & b) & 1, (a & b) >> 1)


def repaired(a, b, column):
    if column == 3:
        left = a & 1
    elif column == 1:
        left = b & 1
    else:
        assert column == 2
        left = 1 - (b >> 1)
    return left, 1 - left


def check():
    cases = passing = 0
    for a, column, b in product(range(4), repeat=3):
        if not good(a, column):
            continue
        cases += 1
        fixed = repaired(a, b, column)
        assert sum(fixed) == 1
        if good(a, b):
            assert fixed == original(a, b)
            passing += 1
    # All possible patterns on a full 2-by-2 truth table, with a
    # designated passing Bob column, including repeated rows or columns.
    maps = 0
    for a0, a1, b0, b1 in product(range(4), repeat=4):
        if good(a0, b0) and good(a1, b0):
            maps += 1
            for a, b in product((a0, a1), (b0, b1)):
                if good(a, b):
                    assert original(a, b) == repaired(a, b, b0)
    # No separated XOR agrees with the first product on all six
    # passing pairs of the unrestricted local input.
    cycle = [(a, b) for a, b in product((1, 2, 3), repeat=2) if good(a, b)]
    assert len(cycle) == 6
    assert sum(original(a, b)[0] for a, b in cycle) % 2 == 1
    for p, q in product(range(8), repeat=2):
        assert any((((p >> (a-1)) ^ (q >> (b-1))) & 1) != original(a, b)[0]
                   for a, b in cycle)
    print(cases, "local triples,", passing, "passing triples,", maps,
          "maps, 64 XOR assignments excluded on six-cycle")


if __name__ == "__main__":
    check()
