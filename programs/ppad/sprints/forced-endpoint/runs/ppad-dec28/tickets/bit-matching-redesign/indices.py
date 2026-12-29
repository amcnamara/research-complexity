"""Pair counts and two orientations of the compressed public index list."""
from collections import Counter
from itertools import combinations


def index(i, seed, length):
    b = (length-1).bit_length()
    offset = seed & ((1 << length)-1)
    diagonals = seed >> length
    v = offset
    for j in range(length):
        v ^= (((diagonals >> j) & i).bit_count() % 2) << j
    assert 0 <= diagonals < 1 << (length+b-1)
    return v


def check(length):
    r = 1 << length
    b = (length-1).bit_length()
    d = 2*length+b
    checked = 0
    for i, j in combinations(range(length), 2):
        # Final parity bit of the seed is independent of both indices.
        triples = Counter((index(i, x >> 1, length), index(j, x >> 1, length),
                           x.bit_count() % 2) for x in range(1 << d))
        assert len(triples) == 2*r*r
        assert set(triples.values()) == {1 << (b-1)}
        checked += sum(triples.values())
    return checked


if __name__ == "__main__":
    print("index pairs with colour", sum(check(length) for length in (4, 6)))
