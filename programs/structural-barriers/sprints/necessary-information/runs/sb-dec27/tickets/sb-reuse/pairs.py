"""Exact structural checks for the two h=t=6 partitions in pairs.md.

No optimization code. For each distinct local support verify a single decoder
for all cells, including orientations, controls and coincident table entries.
Indices and row numbers are zero based here.
"""

from collections import defaultdict
from itertools import combinations, permutations, product

ALPHABET = range(6)
ROWS = range(6)
WORDS = tuple(product(ALPHABET, repeat=6))


def side(i):
    return int(i >= 2)


def stars():
    for i in ALPHABET:
        others = [j for j in ALPHABET if side(i) != side(j)]
        for j, k in permutations(others, 2):
            yield i, j, k


TAGS = dict(zip(product([0], ALPHABET, ALPHABET, ALPHABET), stars()))
THIRD = (0, 1, 1, 3, 3, 5)
OFFSET = (0, 0, 1, 0, 1, 0)


def partition(tied):
    cells = defaultdict(list)
    for x in WORDS:
        tag = x[2:]
        name = (x[0], x[1], THIRD[x[2]], *x[3:])
        if tag in TAGS:
            i, j, k = TAGS[tag]
            special = {(i, i), (i, k), (j, i) if tied else (j, k)}
            if x[:2] in special:
                name = (-1, -1, *tag)
        cells[name].append(x)
    assert len(cells) == 4 * 6**5 - 2 * len(TAGS) <= 2**15
    return tuple(cells.values())


def single_slot(u, a):
    if u < 2:
        return side(a)
    return OFFSET[a] if u == 2 else 0


def decoder_slots(u, v, a, c, tied, control):
    """Positions of the two answers in the three data bits, given reader data."""
    if u == v:
        assert a == c
        return (single_slot(u, a),) * 2
    if u > v:
        return decoder_slots(v, u, c, a, tied, control)[::-1]
    if (u, v) == (0, 1):
        if tied:
            return (0 if side(a) == control else 1,
                    0 if side(c) == control else 2)
        if a == c:
            return (0, 0)
        return (0 if side(a) != side(c) else 1, 2)
    # The fixed index has its own slot. A coincidence reuses that slot.
    if a == c:
        return (0, 0)
    if v == 2 and c != 0:
        return (0, 1 + OFFSET[c])
    return (1 + single_slot(u, a), 0)


def valid_slots(u, v, support, tied, control):
    data = set()
    for a, c in support:
        r, s = decoder_slots(u, v, a, c, tied, control)
        data.update(((a, r), (c, s)))
    # An injection from indices to slots works for all table assignments.
    assert all(0 <= r < 3 for _, r in data)
    return len({i for i, _ in data}) == len(data) == len({r for _, r in data})


def check_partition(tied):
    cells = partition(tied)
    supports = defaultdict(set)
    for cell in cells:
        for u, v in combinations(ROWS, 2):
            supports[u, v].add(frozenset((x[u], x[v]) for x in cell))
        for u in ROWS:
            supports[u, u].add(frozenset((x[u], x[u]) for x in cell))
    unions = {}
    for (u, v), family in supports.items():
        unions[u, v] = {frozenset(i for pair in rel for i in pair) for rel in family}
        assert max(map(len, unions[u, v])) <= (2 if u == v else 3)
        for rel in family:
            if u == v:
                assert len({single_slot(u, a) for a, _ in rel}) == len(rel)
            controls = (0, 1) if tied and (u, v) == (0, 1) else (None,)
            assert any(valid_slots(u, v, rel, tied, bit) for bit in controls)
            assert any(valid_slots(v, u, [(c, a) for a, c in rel], tied, bit)
                       for bit in controls)
    assert max(map(len, unions[0, 1])) == 3
    assert max(map(len, unions[0, 0])) == 2
    print("tied" if tied else "free", len(cells), "cells,",
          sum(map(len, supports.values())), "distinct local supports")
    return unions, supports[0, 1]


def obstruction(tied_supports):
    # Under saturation, every message is used for each marked cell. Outputs
    # for the same index must agree throughout the three observed pairs.
    tied_to_diagonal = set()
    for i, j, k in stars():
        assert frozenset(((i, i), (i, k), (j, i))) in tied_supports
        tied_to_diagonal.update(((i, k, 0), (j, i, 1)))
    for i, j, k in stars():
        assert (i, k, 1) in tied_to_diagonal and (j, i, 0) in tied_to_diagonal
    assert {frozenset((j, k)) for i, j, k in stars() if i == 0} == {
        frozenset(pair) for pair in combinations(range(2, 6), 2)
    }
    # Conditioning on one center value gives four rows. Every leaf needs
    # two ones, and equal or complementary columns cannot cover four pairs.
    types = {min(mask, mask ^ 15) for mask in range(16) if mask.bit_count() == 2}
    assert len(types) == 3 < 4


if __name__ == "__main__":
    assert len(TAGS) == 32
    free, _ = check_partition(False)
    tied, joint = check_partition(True)
    assert free == tied  # equality of union families even before taking maxima
    obstruction(joint)
    mandatory = sum(len(set(x)) >= 3 for x in WORDS)
    assert mandatory == 6**6 - 6 - 15 * (2**6 - 2) == 45720 > 2**15
    print("Equal union families. Three column types for four leaves.",
          mandatory, "mandatory singleton cells at union bound two.")
