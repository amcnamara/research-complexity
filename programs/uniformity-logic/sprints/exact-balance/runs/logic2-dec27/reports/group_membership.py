"""Replay DECIDE's returned membership comparison for group-omission.md.

The last index in each tally is the abstention sentinel. The checks below
use finite weighted answer vectors, without assuming unique path histories.
"""
from itertools import product
from math import prod


def tallies(counts, n):
    size = len(counts)
    assert 1 <= size <= 1 << n
    yes = [c << (2*n+2) for c in counts]
    totals = [0]*(size+1)
    # Each zero is a single default. A one has every successful trial
    # times the free copies. Invalid trials are absent from A.
    for mask in product((0, 1), repeat=size):
        copies = prod(yes[i] for i, hit in enumerate(mask) if hit)
        choice = mask.index(0) if 0 in mask else size
        totals[choice] += copies
    a = prod(1+y for y in yes)
    assert sum(totals) == a
    # Separately compute the number of seeds with first negative at i.
    for i in range(size):
        assert totals[i] == prod(yes[:i])*prod(1+y for y in yes[i+1:])
    assert totals[-1] == prod(yes)
    expected = counts.index(0) if 0 in counts else size
    assert [i for i, votes in enumerate(totals) if 2*votes > a] == [expected]
    # The source tests only real labels, even on a full group.
    return [i for i, votes in enumerate(totals[:-1]) if 2*votes > a]


def run():
    full = partial = 0
    for size in range(1, 7):
        for counts in product((0, 1, 3, 13), repeat=size):
            winners = tallies(counts, 3)
            if 0 in counts:
                assert winners == [counts.index(0)]
                partial += 1
            else:
                assert not winners
                full += 1
    assert (full, partial) == (1092, 4368)
    print(full+partial, "vectors,", full, "abstentions,", partial, "first omissions")

    # Small set illustrations. Here L is an abstract slot count.
    slots = [{0, 1}, {2, 3}]
    domain = set(range(8))
    union = set.union(*slots)
    assert len(union) == 2*len(slots) and union < domain
    assert not tallies(tuple(int(i in union) for i in range(len(slots)+1)), 3)
    assert tallies(tuple(int(i in union) for i in range(7)), 3) == [4]
    slots = [{0}, domain]
    assert {0} in slots and set.union(*slots) == domain
    assert not tallies(tuple(sum(i in slot for slot in slots) for i in range(8)), 3)
    print("covered prefix and full-union controls passed")


if __name__ == "__main__":
    run()
