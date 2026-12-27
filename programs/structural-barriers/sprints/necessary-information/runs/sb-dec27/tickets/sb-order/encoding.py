"""All invertible affine presentations on four bits, enumerated as functions."""

from itertools import product
from collections import Counter


def linear(cols, v):
    out = 0
    for j, col in enumerate(cols):
        if v & (1 << j):
            out ^= col
    return out


def check():
    # A mask for each possible output vector of an invertible linear map
    # at all 16 inputs is unnecessary. Tabulate the image directly.
    values = range(16)
    histogram = Counter()
    for cols in product(range(1, 16), repeat=4):
        rows = tuple(linear(cols, v) for v in values)
        if len(set(rows)) != 16:
            continue
        odds = sum((c.bit_count() & 1) << i for i, c in enumerate(cols))
        # At each position check every edge of the input cube. Flipping
        # that position either always toggles the selector or never does.
        for i in range(4):
            changes = {(rows[v].bit_count() ^ rows[v ^ (1 << i)].bit_count()) & 1
                       for v in values}
            assert changes == {(odds >> i) & 1}
        for offset in values:
            for v, y in enumerate(rows):
                selector = (y ^ offset).bit_count() & 1
                assert selector == (((v & odds).bit_count() + offset.bit_count()) & 1)
            histogram[odds] += 1
    assert histogram == Counter({m: 21504 for m in range(1, 16)})
    print(f"affine bijections={sum(histogram.values())}, "
          f"full support={histogram[15]}, proper support={sum(histogram.values())-histogram[15]}")

    # The elementary recoding. Test all two- and three-bit addresses.
    for h in (4, 8):
        for physical in range(1 << h):
            before = physical & ~1
            request = before.bit_count() & 1
            logical = physical ^ ((physical & 1) << 1)
            assert logical.bit_count() % 2 == request
            assert logical ^ ((logical & 1) << 1) == physical
            for pair in product(range(h), repeat=2):
                i = pair[request]
                late = physical & 1
                response = ((before | late) >> i) & 1
                if i == 1:
                    response ^= late
                assert response == (logical >> pair[logical.bit_count() % 2]) & 1
        print(f"h={h}: {h*h*(1 << h)} answers with the first bit read after the reply")


if __name__ == "__main__":
    check()
