"""Check difference containment for the shortened deletion update.
The 3-bit examples exercise fibers before activation, not just the true index.
"""
from collections import Counter
from itertools import product
from forget import exact, lists, names, subspaces, units
from switches import apply


def test(C, W, r, phi, decrease, counts):
    old = exact(C, W, r)
    K = {y for y in W if not y & phi}
    new = exact(C, K, r-decrease)
    diff = {(y, 0) for y in K if C[y] & ((1 << r)-1) == 0}
    for j, prev in product(lists, repeat=2):
        assert diff <= old[prev, 0] and diff <= new[j, 0]
    gained = set()
    for j, name, c in product(lists, names, range(2)):
        for shift in ([0, 1 << (r-1)] if decrease else [0]):
            rhs = name ^ c*j ^ shift
            source = {y for y in K if (C[y] ^ rhs) & ((1 << r)-1) == 0}
            for y in source:
                assert (y, c) in new[j, name]
                assert {(y ^ w, 0) for w in source} == diff
                gained.add((j, name, y, c))
            counts["filtered"] += bool(source)
            counts["multiple"] += len(source) > 1
    assert gained == {(j, name, y, c) for (j, name), rows in new.items() for y, c in rows}
    counts["steps"] += 1
    counts["different rank"] += r != len(W).bit_length()-1
    # Directly copying a previously bad map to a good destination can
    # carry two incompatible old values into the same cell.
    for prev in lists:
        for h in ((1, 2, 4), (1, 2, 8), (2, 4, 8)):
            clean = len({apply(h, y ^ (z << 3)) for y,z in new[prev, 0]}) == len(new[prev, 0])
            bad = len({apply(h, y ^ (z << 3)) for y,z in old[prev, 0]}) != len(old[prev, 0])
            counts["copy premise fails"] += not decrease and clean and bad


if __name__ == "__main__":
    stats = Counter()
    for rows in ((1, 2, 4), (0, 0, 0), (1, 3, 5), (3, 5, 6), (7, 7, 7)):
        proj = [apply(rows, y) for y in range(8)]
        for space, index, bit in product(subspaces(), range(4), units):
            for drop in range(1 + int(index > 0 and any(y & bit for y in space))):
                test(proj, space, index, bit, drop, stats)
    print(dict(stats))
    assert len(stats) == 5 and min(stats.values()) > 0
