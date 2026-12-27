"""Check the shared lower producer used in 2026-12-27-005846-prices.md.

Run with python3 -B split_prices.py. This covers the finite fit argument at
8892fe929933d6a97df9db715919d758261cc9f1 on four labels. A supplied proof
has a true lower support. We test all such supports, including redundant
ones. Each hole outside the new root sees a whole other proof. We allow
every possible row support and every outside support containing such a proof.
The asymptotic marker bound and the bank argument are separate hand proofs.
"""

from collections import Counter
from itertools import combinations


def check_split(n, fits, a, p, b, counts):
    words = range(1 << n)
    parent = [
        x.bit_count() > b or (x.bit_count() >= a and not fits[x]) for x in words
    ]
    low = [parent[x] or x.bit_count() >= p for x in words]
    high = [parent[x] and x.bit_count() >= p for x in words]
    counts["splits"] += 1
    for x in words:
        enabled = [y for y in words if low[y] and y & x == y]
        accepted = False
        for left in enabled:
            for right in enabled:
                if not fits[left | right]:
                    assert parent[x]
                    accepted = True
                counts["pairs"] += 1
        assert (high[x] or accepted) == parent[x]
        if parent[x] and not high[x]:
            # Even a producer enabling just one of these choices works.
            assert enabled and all(not fits[y] for y in enabled)

        if not low[x]:
            continue
        assert len(fits[x]) <= 1
        for row in words:
            # Column with no fit, or a row label outside the unique fit.
            covered = not fits[x] or any(
                row & (1 << j) and not (fits[x][0] & (1 << j)) for j in range(n)
            )
            assert covered == (not fits[row | x])
            counts["entries"] += 1


def check_families(n):
    counts = Counter()
    words = range(1 << n)
    for d in range(1, n):
        # Smaller sets never contain a relevant support of size at least d.
        blocks = [y for y in words if y.bit_count() >= d]
        for k in range(len(blocks) + 1):
            for family in combinations(blocks, k):
                if any((y & z).bit_count() >= d for y, z in combinations(family, 2)):
                    continue
                counts["families"] += 1
                fits = [[y for y in family if x & y == x] for x in words]
                for a in range(d, n):
                    for p in range(a + 1, n + 1):
                        for b in range(p, n + 1):
                            check_split(n, fits, a, p, b, counts)
    return counts


if __name__ == "__main__":
    result = check_families(4)
    assert result == dict(families=166, splits=925, pairs=127545, entries=128144)
    print(dict(result))
