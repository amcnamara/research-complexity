"""Finite checks of the common table and the shortened walk estimate.

Equality of the two halves stands in for the exact threshold witness.
There is no synthesis or circuit minimization in these tests.
"""
from itertools import product
from math import ceil, log2


def observations(x, recode, exception):
    # A reader on the opposite half fixes the mode. The later four
    # readers can process their local bits using the whole prefix.
    z = x >> 8 & 1
    mode = z
    for j, code in enumerate(recode):
        pair = x >> (2 * j) & 3
        if j == exception[0]:
            bit = (exception[1] >> pair) & 1
        else:
            value = int(pair != 0) if mode else int(pair == 3)
            bit = (code >> value) & 1
        bit ^= ((z * z + j) % 7) & 1
        z = 2 * z + bit
    return z


def common():
    # AND identifies 11, OR identifies 00. Each left pattern defeats
    # just one of those tests by changing the low bit of a pair.
    tested = 0
    covered = 0
    for phase in range(2):
        # Swap which pair of groups gets the ones. Swap the mode
        # position in the common pattern by varying the selector pin.
        base = 0b11110000 if phase == 0 else 0b00001111
        x = base | (base << 8)
        hits = [j for j in range(4) if (base >> (2 * j) & 3) == 3 * phase]
        assert len(hits) == 2
        for codes in product(range(4), repeat=4):
            for exception in [(-1, 0), *product(range(4), range(16))]:
                ref = observations(x, codes, exception)
                misses = 0
                for j in hits:
                    alt = x ^ (1 << (2 * j))
                    assert alt >> 8 != alt & 255
                    if observations(alt, codes, exception) == ref:
                        misses += 1
                assert misses >= 1
                covered += misses == 2
                tested += 1
        # Two exceptions can distinguish both selected alternatives.
        assert all(((x ^ (1 << (2 * j))) >> (2 * j) & 1)
                   != (x >> (2 * j) & 1) for j in hits)
    print("histories", tested, "both invisible", covered)


def lengths():
    # In units with d = n^4 log n. The bounds are dimensionless.
    last = float("inf")
    for j in range(8, 81):
        n = 1 << j
        a = (2 * n + j - 1) // j
        length = 2 * a
        lam = ceil(2 ** (j / 4))
        d = n**4 * j
        equal = length * (length - 1) / 2 * lam / d * 2 ** (n / a)
        forbidden = length * (length * lam / d)**0.5 * 2 ** (n / length)
        assert equal + forbidden < last
        assert log2(equal + forbidden) < 0
        last = equal + forbidden
    print("walk estimates", 73, "last bound", f"{last:.6g}")


if __name__ == "__main__":
    common()
    lengths()
