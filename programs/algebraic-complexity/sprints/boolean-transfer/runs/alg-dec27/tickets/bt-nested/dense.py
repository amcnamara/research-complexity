"""Checks for dense.md using only integer arithmetic."""
from collections import Counter
from itertools import combinations, product
from math import prod


def partition(q, p, bins, a, b, c):
    return tuple(((a * x * x + b * x + c) % p) % bins for x in range(q))


def cover():
    d, q, p = 4, 32, 37
    bins = 4*d
    remaining = set(combinations(range(q), d))
    total = len(remaining)
    isolated = used = 0
    for c, a, b in product(range(p), repeat=3):
        lab = partition(q, p, bins, a, b, c)
        isolated += sum(n == 2 for n in Counter(lab[:d]).values())
        if not remaining:
            continue
        used += 1
        remaining = {t for t in remaining
                     if 2 not in Counter(lab[x] for x in t).values()}
    assert not remaining
    assert 16 * isolated >= (d-1) * p**3
    print("live sets, covering prefix, isolated-pair sum, sampled partitions",
          total, used, isolated, p**3)


def compressed_value(positions, s):
    # s entries are ±1 for fixed signs and 0 for an average. Use a common
    # positive denominator for all entries of a restricted block.
    t = len(s)**2
    return t**len(positions) + prod(t + s[i] for i in positions)


def merged_pairs():
    # Two explicitly weighted members of the degree-two family.
    # For D=2 the constant polynomial groups the pair on every slice.
    q = 8
    large = tuple(range(q))
    denom = (q*q)**q
    trials = 0
    for i, j in combinations(range(q), 2):
        rest = [x for x in large if x != i and x != j]
        for spec in product((-1, 0, 1), repeat=q-2):
            s = [0]*q
            for x, v in zip(rest, spec):
                s[x] = v
            values = []
            for si, sj in product((-1, 1), repeat=2):
                s[i], s[j] = si, sj
                first = 2**(q-1)*compressed_value(large, s)
                second = prod(compressed_value((x,), s) for x in large)
                merged = first + 2*second
                assert 0 < merged <= 3 * 2**q * (q*q+1)**q
                values.append(merged)
            assert values[0]*values[3] != values[1]*values[2]
            trials += 1
    print("merged full-rank pair slices", trials, "common denominator", 3*2**q*denom)


def four_pairs():
    q, d, p = 128, 8, 131
    lab = partition(q, p, 4*d, 0, 1, 0)
    blocks = [[i for i in range(q) if lab[i] == j] for j in range(4)]
    # Keep two positions from each of these four blocks and fix or average
    # all other positions. Omit the positive scalar from the other blocks.
    rows = list(product((-1, 1), repeat=4))
    for mode in (-1, 0, 1):
        matrix = []
        for r in rows:
            row = []
            for c in rows:
                s = [mode]*q
                for j, block in enumerate(blocks):
                    s[block[0]], s[block[1]] = r[j], c[j]
                row.append(prod(compressed_value(block, s) for block in blocks))
            matrix.append(row)
        # Fraction-free elimination of the actual rational matrix after
        # clearing its common denominator. Check every pivot and division.
        prev = 1
        for i in range(len(rows)):
            pivot = matrix[i][i]
            assert pivot
            for j in range(i+1, len(rows)):
                for k in range(i+1, len(rows)):
                    n = pivot*matrix[j][k] - matrix[j][i]*matrix[i][k]
                    matrix[j][k], rem = divmod(n, prev)
                    assert rem == 0
            prev = pivot
    print("four-pair rank", len(rows), "under 3 outside settings")


if __name__ == "__main__":
    cover()
    merged_pairs()
    four_pairs()
