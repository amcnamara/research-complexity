"""Exact checks of nested face retention and the two forbidden layers."""

from itertools import combinations, product


def decode(z):
    return sum(b << j for j, b in enumerate(z))


def encode(t, width):
    assert 0 <= t < 2**width
    return tuple((t >> j) & 1 for j in range(width))


def penalty(data, digits, mask):
    count = sum(data[j] for j in mask)
    diff = count - decode(digits)
    return diff * (diff - 1)


def expansion(data, digits, mask):
    terms = [data[j] for j in mask] + [-(v << i) for i, v in enumerate(digits)]
    return sum(t*t-t for t in terms) + 2*sum(x*y for x, y in combinations(terms, 2))


def check(rows, rounds):
    d = rows.bit_length()
    bits = list(product((0, 1), repeat=rows))
    labels = list(range(rows))
    masks = [a for k in range(1, rows + 1) for a in combinations(labels, k)]
    trials = 0
    for path in product(masks, repeat=rounds):
        for b in bits:
            recorded = []
            for i, a in enumerate(path):
                for c in masks:
                    test = encode(1, d)
                    hit = sum(b[j] for j in c)
                    assert penalty(b, test, c) == (hit - 1)*(hit - 2)
                    assert penalty(b, test, c) == expansion(b, test, c)
                    assert all(penalty(b, recorded[j], path[j]) == 0 for j in range(i))
                    trials += 1
                recorded.append(encode(sum(b[j] for j in a), d))
                assert penalty(b, recorded[-1], a) == 0
                # No constraint imposed on future bits.
                assert all(penalty(b, recorded[j], path[j]) == 0 for j in range(i+1))
    return trials


if __name__ == "__main__":
    print("Nested trials", check(2, 4) + check(4, 2))
    for m in range(1, 41):
        for t in range(2*m+1):
            d = (2*m).bit_length()
            assert decode(encode(t, d)) == t
            for z in range(1 << d):
                assert (t-z)*(t-z-1) >= 0
    print("Integer levels verified up to 80 labels")
