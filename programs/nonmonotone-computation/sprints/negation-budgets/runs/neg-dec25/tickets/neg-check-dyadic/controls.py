"""Exact controls for the three statements. No measurement of optimal circuit size."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb


def drops(row):
    return [i for i in range(1, len(row)) if row[i - 1] > row[i]]


def cut(row):
    """Return cut indices for upper OR (lower AND NOT split)."""
    split = next(iter(drops(row)), 8)
    lower = next((i for i in range(split) if row[i]), 8)
    upper = next((i for i in range(split, 8) if row[i]), 8)
    return lower, split, upper


def phase(shift):
    row = [0]
    for i in range(3):
        row.extend(((1, 0), (0, 0), (1, 1))[(i + shift) % 3])
    return tuple(row + [1])


def audit_tables():
    rows = [r for r in product(range(2), repeat=8) if len(drops(r)) <= 1]
    for r in rows:
        lo, split, hi = cut(r)
        for i in range(8):
            assert r[i] == ((i >= hi) | ((i >= lo) & (i < split)))
    winners = []
    for triple in combinations_with_replacement(rows, 3):
        if all(sum(r[i] == (i & 1) for r in triple) >= 2 for i in range(8)):
            assert sorted(t for r in triple for t in drops(r)) == [2, 4, 6]
            winners.append(triple)
    assert tuple(sorted(map(phase, range(3)))) in winners
    print("one-fall-or-less rows, unordered triples, passing triples",
          len(rows), comb(len(rows) + 2, 3), len(winners))


def merge(a, b):
    if len(a) == 1:
        return (a[0] | b[0], a[0] & b[0])
    odds = merge(a[::2], b[::2])
    evens = merge(a[1::2], b[1::2])
    bits = [bit for pair in zip(odds, evens) for bit in pair]
    for j in range(1, len(bits) - 1, 2):
        x, y = bits[j:j + 2]
        bits[j:j + 2] = [x | y, x & y]
    return tuple(bits)


def sorting(bits):
    if len(bits) == 1:
        return bits
    m = len(bits) // 2
    return merge(sorting(bits[:m]), sorting(bits[m:]))


def audit_network():
    count = 0
    for n in [1, 2, 4, 8, 16]:
        for bits in product(range(2), repeat=n):
            assert sorting(bits) == (1,) * sum(bits) + (0,) * (n - sum(bits))
            count += 1
    print("sorting inputs", count)


# A block has bits x,y. Take g=x AND y and v=x. The four states encode
# (x,y) as 2*x+y. State 2 raises the rank on a negative input.
def source(blocks):
    pieces = [(int(b == 3), b >> 1) for b in blocks]
    rank = sum(v for _, v in pieces)
    cuts = [1]
    for j in range(4):
        cuts.append(int(any(rank + g >= j + 1 for g, _ in pieces)))
        if j < 3:
            cuts.append(int(rank >= j + 1))
    high = cuts[4]
    low = 1 - high
    second = (low & cuts[2]) | (high & cuts[6])
    other = 1 - second
    label = ((low & other & cuts[1]) | (low & second & cuts[3]) |
             (high & other & cuts[5]) | (high & second & cuts[7]))
    assert label == (3 in blocks)
    score = 2 * rank + label
    assert cuts == [int(score >= j) for j in range(8)]
    return score, label


def audit_boundary():
    words = list(product(range(4), repeat=3))
    answers = {}
    for w in words:
        score, label = source(w)
        ranks, ys = [], []
        for p in range(3):
            row = phase(p)
            lo, split, hi = cut(row)
            r = int(score >= split)
            y = int(score >= hi or (score >= lo and not r))
            odd_lo = (score >= hi) or (score >= lo) or r
            odd_hi = r and (score >= hi)
            assert r + y == odd_lo + odd_hi
            ranks.append(r)
            ys.append(y)
        assert sum(y != label for y in ys) <= 1
        answers[w] = sum(ranks), sum(ys), label

    tests = 0
    for j in range(18):
        e, rem = divmod(2**j, 3)
        for exact in range(rem + 1):
            # e completed triples and up to rem additional exact rows.
            # Perfect continuation on unfinished prefixes is allowed.
            size = 3 * e + exact
            for i in range(3):
                for prev in product(range(3), repeat=i):
                    base = prev + (0,) * (3 - i)
                    start = e * answers[base][0]
                    values = []
                    for b in range(4):
                        w = prev + (b,) + (0,) * (2 - i)
                        rank, yes, label = answers[w]
                        Y = e * yes + exact * label
                        assert (size - Y if label else Y) <= e
                        values.append(e * rank + Y >= start + size - e)
                    # Even nonzero baselines permit a false positive when
                    # no exact row is present. One more row suffices.
                    assert values[3] and values[2] == (exact == 0)
                    assert (values == [False, False, False, True]) == (exact > 0)
                    tests += 1
    print("source inputs, restricted comparisons", len(words), tests)


def audit_stops():
    # Exact finite prefixes of the two-bit rejection sampler. In the
    # capped version charge a much larger exact circuit on total rejection.
    for k in range(9):
        depth = 2 * k
        leaves = 4**k
        cost = [1, 5, 9, leaves**2]
        work = bits = 0
        counts = [0] * 4
        for word in range(leaves):
            used = 0
            row = 3
            while used < depth and row == 3:
                used += 2
                row = (word >> (depth - used)) & 3
            counts[row] += 1
            work += cost[row]
            bits += used
        assert counts == [leaves // 3] * 3 + [1]
        assert work == sum(cost[:3]) * (leaves // 3) + cost[3]
        total = sum(Fraction(2**i % 3, 2**i) for i in range(depth))
        assert Fraction(bits, leaves) == total == Fraction(8, 3) * (1 - Fraction(1, leaves))
    print("capped rejection trees, deepest tape prefixes", 9, leaves)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    audit_tables()
    audit_network()
    audit_boundary()
    audit_stops()
