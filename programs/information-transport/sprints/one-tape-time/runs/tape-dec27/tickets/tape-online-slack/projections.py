"""Exact finite checks on projection dimensions and entropy deficits.

The row masks and sets below concern only the binary linear maps.
Run with the standard library and assertions enabled.
"""

from collections import defaultdict
from itertools import combinations
from math import prod


def support_rows(n):
    return [sum(1 << (i-(1 << j)) for j in range(i.bit_length()))
            for i in range(n)]


def dimension(rows):
    basis = {}
    for v in rows:
        while v:
            k = v.bit_length()
            if k not in basis:
                basis[k] = v
                break
            v ^= basis[k]
    return len(basis)


def part(n, mask, rows):
    p = (n-1).bit_length()
    side = [i for i in range(n) if (mask >> i) & 1]
    size = len(side)
    r = dimension(rows[i] & ~mask for i in side)
    total = low = 0
    for j in range(p):
        h = 1 << j
        groups = defaultdict(lambda: [[], []])
        for i in side:
            groups[i % h][(i // h) % 2].append(i)
        cost = 0
        keep = []
        for a, b in groups.values():
            cost += 2*min(len(a), len(b))
            for i in max((a, b), key=len):
                if i >= h and not (mask >> (i-h)) & 1:
                    keep.append(i)
        keep.sort()
        for pos, i in enumerate(keep):
            assert (rows[i] >> (i-h)) & 1
            assert not any((rows[i] >> (l-h)) & 1 for l in keep[:pos])
        lost = sum(i < h for i in side)
        assert size - cost - lost <= len(keep) <= r
        total += cost
        low += lost

    # All logarithm comparisons use integers, including the empty part.
    assert (1 << total) <= size**size
    assert (1 << (p*(size-r))) <= (1 << low) * size**size
    return r


def partitions(n):
    """Set partitions of n indices as lists of nonempty masks."""
    if not n:
        yield []
        return
    i = 1 << (n-1)
    for old in partitions(n-1):
        yield old + [i]
        for j in range(len(old)):
            yield old[:j] + [old[j] | i] + old[j+1:]


def all_parts():
    cases = sets = 0
    for n in range(2, 15):
        rows = support_rows(n)
        ranks = [part(n, mask, rows) for mask in range(1 << n)]
        cases += len(ranks)
        if n <= 9:
            p = (n-1).bit_length()
            for blocks in partitions(n):
                h = max(s.bit_count() for s in blocks)
                slack = sum(ranks[s] for s in blocks)
                assert 1 << (p*(n-slack)) <= (1 << ((1 << p)-1)) * h**n
                sets += 1
    print(cases, "individual projections and", sets, "partitions checked")


def check_deficits():
    # For every nonempty donor class C and partition in the indicated range,
    # compare product support with the cost of conditioning on C.
    cases = 0
    for n in range(1, 5):
        rows = support_rows(n)
        p = (n-1).bit_length()
        full = 1 << n
        values = []
        for s in range(full):
            entries = []
            for x in range(full):
                a = sum(1 << i for i, row in enumerate(rows)
                        if (s >> i) & 1 and (row & x).bit_count() % 2)
                entries.append((x & s) | (a << n))
            values.append(entries)
        pieces = list(partitions(n))
        counts = [len(set(row)) for row in values]
        sizes = [prod(counts[b] for b in P) for P in pieces]
        for k in range(1, full+1):
            for C in combinations(range(full), k):
                card = [len({r[i] for i in C}) for r in values]
                for P, ambient in zip(pieces, sizes):
                    support = prod(card[b] for b in P)
                    assert support * full**(p+1) >= ambient * k**(p+1)
                    cases += 1
    print(cases, "partition and nonempty donor-class combinations checked")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    all_parts()
    check_deficits()
