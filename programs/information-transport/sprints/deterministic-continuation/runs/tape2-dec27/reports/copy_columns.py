"""Finite check of the two shortcuts in the 17:03 staffing note.

Toy catalogue only. Bit positions increase with the tape address. Each
four-bit batch has x fast, w slow. The two bits of b give b(0), b(1).
"""
from itertools import product


def normalize(word, b):
    """Undo the shift of w while putting the recovered bits in (x,w) order."""
    return sum(((word >> (2 * (w ^ ((b >> x) & 1)) + x)) & 1) << (2 * x + w)
               for x, w in product(range(2), repeat=2))


def encode(seed, b):
    out = 0
    for pos in range(4):
        w, x = divmod(pos, 2)
        out |= ((seed >> (2*x + (w ^ ((b >> x) & 1)))) & 1) << pos
    return out


def project(seed, offsets):
    return encode(seed, offsets[0]) | (encode(seed, offsets[1]) << 4)


def test():
    comparisons = endings = copied = 0
    for offsets in product(range(4), repeat=2):
        planted = {project(seed, offsets) for seed in range(16)}
        assert 0 in planted and len(planted) == 16
        # An arbitrary larger positive projection set. No other labels used.
        positives = planted | {0x19, 0x42, 0xDE}
        mask = next(z for z in range(256)
                    if all(z ^ v not in positives for v in planted))
        for value in range(256):
            raw = value ^ mask
            test_equal = normalize(raw & 15, offsets[0]) == normalize(raw >> 4, offsets[1])
            assert test_equal == (raw in planted)
            assert not (test_equal or value == mask) or value not in positives
            comparisons += 1
        for seed, tail, relative in product(range(16), range(16), (False, True)):
            # Preserved first batch. Test field of two batches, one free batch.
            ending = mask | (tail << 8)
            if relative:
                ending ^= project(seed, offsets) | (encode(seed, 2) << 8)
            word = encode(seed, 1) | (ending << 4)
            cells = [None] * 16
            absolute = True
            for head in range(len(cells)):
                cells[head] = (word >> head) & 1
                if 4 <= head < 12:
                    absolute &= cells[head] == ((mask >> (head - 4)) & 1)
                copied += 1
            value = sum(bit << j for j, bit in enumerate(cells[4:12]))
            assert value not in positives
            assert absolute == (value == mask)
            assert relative or absolute
            raw = value ^ mask
            assert normalize(raw & 15, offsets[0]) == normalize(raw >> 4, offsets[1])
            endings += 1
    print("field tests, ending trials, copied positions", comparisons, endings, copied)


if __name__ == "__main__":
    test()
