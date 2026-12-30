"""Finite tilted-block and mixed-interval checks for tube.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil


def interval(center, side):
    left = center - F(side, 2)
    right = left + side
    a, b = ceil(left), ceil(right)
    assert b - a == side and a - 1 < left <= a and b - 1 < right <= b
    return range(a, b)


def samples(s, offset):
    for u, v in product(range(s), range(s, 2*s)):
        center = 101*u - F(v, 3) + offset, F(u, 5) - 71*v - offset
        for a, b in product(*(interval(q, s) for q in center)):
            yield u, v, a, b


def check():
    # In each row all displayed affine equations have independent left sides.
    flats = (
        (0, lambda u, v, a, b: ()),
        (1, lambda u, v, a, b: (a - 101*u,)),
        (1, lambda u, v, a, b: (2*u-v,)),
        (2, lambda u, v, a, b: (u, b + 71*v)),
        (2, lambda u, v, a, b: (a - 101*u, b + 71*v)),
        (3, lambda u, v, a, b: (u+v, a - 101*u, b + 71*v)),
        (4, lambda u, v, a, b: (u, v, a - 101*u, b + 71*v)),
    )
    points = seen = 0
    for s, offset in product((1, 2, 3, 4, 7), (0, F(1, 2), F(1, 3), -F(7, 2**113+1))):
        block = list(samples(s, offset))
        assert len(block) == len(set(block)) == s**4
        points += len(block)
        for codimension, key in flats:
            counts = Counter(key(*p) for p in block)
            assert max(counts.values()) <= s**(4-codimension)
            seen += len(counts)
    print("sampled pairs", points, "nonempty sections", seen)


if __name__ == "__main__":
    check()
