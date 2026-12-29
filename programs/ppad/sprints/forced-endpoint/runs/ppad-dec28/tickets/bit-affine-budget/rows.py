"""Finite check of the row-space intersection in LocalRow.lean over F2."""
from itertools import combinations
from functools import reduce
from operator import or_

N, A = 5, 2
WORDS = range(1 << N)
VIEWS = [i for i in WORDS if i.bit_count() <= A]


def span(masks):
    space = frozenset([0])
    for u in masks:
        space |= {v ^ u for v in space}
    return space


def small_support(space):
    return reduce(or_, (v for v in space if v.bit_count() <= A), 0)


def check(space):
    j = small_support(space)
    assert j.bit_count() <= A * (len(space).bit_length()-1)
    # A fiber of the entire vector of readings is a coset of this kernel.
    kernel = [x for x in WORDS if all((x & v).bit_count() % 2 == 0 for v in space)]
    for view in VIEWS:
        differences = {h & view for h in kernel}
        for x in WORDS:
            truncated = x & j
            assert ((x ^ truncated) & view) in differences


if __name__ == "__main__":
    spaces = {span(s) for size in range(4) for s in combinations(WORDS, size)}
    for space in spaces:
        check(space)
    print(len(spaces), "spans,", len(spaces)*len(VIEWS)*len(WORDS), "tests")
    dense = (0b11111, 0b11110)
    assert small_support(dense) == 0 and small_support(span(dense)) == 1
    # Their sum reveals bit zero, so a row reading that bit and the two
    # helpers sees impossibility if both helpers are frozen to zero at x=1.
    assert all((x & 1) == 0 or any((x & u).bit_count() % 2 for u in dense) for x in WORDS)
    print("dense pair, sparse support", small_support(span(dense)))
