"""Small exact checks of the queue distribution in feedback.md."""
from itertools import product


def uniform(table, b):
    """A uniform initial memory bit and two independent uniform symbols."""
    alphabet = 1 << b
    return all(table.count(out) == alphabet for out in range(2 * alphabet))


def transport(table, b, gap):
    """One tick. The table packs the memory above the low-bit symbol."""
    alphabet = 1 << b
    size = 1 << gap
    factor = size >> b
    count = [0] * (2 * size)
    for q in range(2):
        for bits in range(size):
            y, tail = divmod(bits, factor)
            for x in range(alphabet):
                state, z = divmod(table[(q * alphabet + x) * alphabet + y], alphabet)
                count[state * size + tail * alphabet + z] += 1
    return all(n == alphabet for n in count)


def exhaustive():
    cases = good = 0
    for table in product(range(4), repeat=8):
        cases += 1
        ok = uniform(table, 1)
        assert transport(table, 1, 1) == ok
        if ok:
            good += 1
            for gap in range(2, 7):
                assert transport(table, 1, gap)
    assert (cases, good) == (65536, 2520)
    print("one-bit rules", cases, "product-preserving", good)


def two_bits():
    table = []
    for q, x, y in product(range(2), range(4), range(4)):
        # Exchange one of the old middle bits with memory and
        # combine the emitted pair with the fresh rear symbol.
        state = y >> 1
        z = ((q << 1) | (y & 1)) ^ x
        table.append((state << 2) | z)
    assert uniform(table, 2)
    for gap in range(2, 13):
        assert transport(table, 2, gap)
    print("two-bit rule preserves every tested gap from 2 to 12")


if __name__ == "__main__":
    exhaustive()
    two_bits()
