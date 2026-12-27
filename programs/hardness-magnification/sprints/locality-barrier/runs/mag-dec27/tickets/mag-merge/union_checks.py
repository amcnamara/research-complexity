"""A finite check of (13) across all source and test orientations.

n=10, d=2, p=r=1. A small supplied family of centers and their restrictions
stands in for the coefficient tests. The earlier edge words are omitted.
This tests recovery, not membership in MCSP or the asymptotic estimates.
"""

from collections import defaultdict
from itertools import combinations

from checks import binary_rank

N = 1024
ALL = (1 << N) - 1
FORMS = (0b10101010, 0b11001100, 0b11110000, 0b11111111)
STACK = (3 << 8) | 3


def linear_form(row):
    return sum(1 << x for x in range(N) if (x & row).bit_count() % 2)


def antipode(t):
    return int(f"{t:01024b}"[::-1], 2)


def supports(t):
    while t:
        bit = t & -t
        yield bit.bit_length() - 1
        t ^= bit


LITERAL = [linear_form(1 << j) for j in range(10)]
HALVES = LITERAL + [ALL ^ p for p in LITERAL]
PHI = ALL
for row in FORMS:
    PHI &= linear_form(row)
ADDRESS = linear_form(STACK)
MIDDLE = {ADDRESS, ADDRESS ^ ALL}
QUADRATIC = LITERAL[0] & LITERAL[1]
CENTERS = {0, QUADRATIC, antipode(QUADRATIC), ADDRESS}


def quarters():
    assert antipode(PHI) == PHI
    count = 0
    for i, j in combinations(range(10), 2):
        assert binary_rank((*FORMS, STACK, 1 << i, 1 << j)) == 7
        for p in (LITERAL[i], ALL ^ LITERAL[i]):
            for q in (LITERAL[j], ALL ^ LITERAL[j]):
                for cell in MIDDLE:
                    assert (PHI & p & q & cell).bit_count() == N // 128
                    count += 1
    return count


def generate():
    original = {g ^ e for g in CENTERS for e in [0, *(1 << x for x in range(N))]}
    markers = defaultdict(dict)
    added = set()
    for p in HALVES:
        q = ALL ^ p
        assert q == antipode(p)
        for g in CENTERS:
            center = (g & p) ^ ((antipode(g) ^ PHI) & q)
            assert center ^ antipode(center) == PHI
            assert (center & p) == (g & p)
            markers[p][g & p] = center & q
            added.add(center)
            for x in supports(p):
                t = center ^ (1 << x) ^ (1 << (x ^ (N - 1)))
                markers[p][t & p] = t & q
                added.add(t)
    assert all(t ^ antipode(t) == PHI for t in added)
    return original, markers, added


def columns(tables, p):
    by_row = defaultdict(set)
    for t in tables:
        by_row[t & p].add(t & ~p)
    return by_row


def test_all_splits():
    original, markers, added = generate()
    accepted = original | added | MIDDLE
    private = live = mixed = 0
    for p in HALVES:
        q = ALL ^ p
        before = columns(original | MIDDLE, p)
        assert len(set(map(frozenset, before.values()))) < len(before)
        rows = columns(accepted, p)
        by_column = columns(accepted, q)
        assert len(set(map(frozenset, rows.values()))) == len(rows)
        live += len(rows)
        for row, outside in markers[p].items():
            assert by_column[outside] == {row}
            private += 1
        for outside, candidates in by_column.items():
            unmarked = [row for row in candidates if row not in markers[p]]
            assert len(unmarked) <= 1
            if unmarked and len(candidates) > 1:
                mixed += 1
                assert outside in markers[q]
    assert mixed
    print("base", len(original), "added", len(added), "union", len(accepted))
    print("private columns", private, "live rows", live, "mixed columns", mixed)


if __name__ == "__main__":
    print("quarter fibers", quarters())
    test_all_splits()
