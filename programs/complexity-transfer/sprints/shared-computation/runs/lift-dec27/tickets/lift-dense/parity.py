"""Exhaustive finite checks on tiny bipartite graphs and the three-wire example."""

from collections import Counter
from itertools import permutations, product

from networks import rank, submatrix, transpose


def words(n):
    """List the determinants' signed monomials on the full n by n array."""
    for p in permutations(range(n)):
        w = sum(1 << (n*i+j) for i, j in enumerate(p))
        inv = sum(x > y for i, y in enumerate(p) for x in p[:i])
        yield w, (-1)**inv


def forced_degree(matches):
    # Toggle the parity of the count for every subset of each matching.
    odd = set()
    for m, _ in matches:
        a = m
        while True:
            odd.symmetric_difference_update([a])
            if not a:
                break
            a = (a-1) & m
    return min(a.bit_count() for a in odd)


def signs(rows, matches):
    # Gauge away the signs on a spanning forest by row and column flips.
    n = len(rows)
    colors = list(range(2*n))
    chords = []
    for i, row in enumerate(rows):
        for j in range(n):
            if row >> j & 1:
                x, y = colors[i], colors[n+j]
                if x == y:
                    chords.append(1 << (n*i+j))
                else:
                    colors = [x if z == y else z for z in colors]

    def order(x):
        return (x & -x).bit_length()-1 if x else n+1

    det = per = n+1
    for which in range(1 << len(chords)):
        mask = sum(z for j, z in enumerate(chords) if which >> j & 1)
        coeffs = [((-1)**((m & mask).bit_count()), sign) for m, sign in matches]
        det = min(det, order(sum(t*s for t, s in coeffs)))
        per = min(per, order(sum(t for t, _ in coeffs)))
    return det, per


def partitions(items):
    if not items:
        yield []
        return
    key, *rest = items
    for blocks in partitions(rest):
        yield [[key]] + blocks
        for j, b in enumerate(blocks):
            yield blocks[:j] + [b+[key]] + blocks[j+1:]


def tiny():
    counts = Counter()
    for n in range(1, 5):
        all_words = list(words(n))
        blocks = list(partitions(list(range(n))))
        allowed = [[w for w in range(1 << n) if w >> i & 1 and w.bit_count() <= 3]
                   for i in range(n)]
        for rows in product(*allowed):
            if any(x.bit_count() > 3 for x in transpose(rows)):
                continue
            a = sum(row << (n*i) for i, row in enumerate(rows))
            matches = [(w, s) for w, s in all_words if w & a == w]
            b = n-rank(rows)
            d = forced_degree(matches)
            val, pval = signs(rows, matches)
            split = n-min(sum(rank(submatrix(rows, v, v)) for v in block) for block in blocks)
            assert b <= val == d <= split
            assert d <= 2*pval and pval <= d
            counts["tested"] += 1
            counts["degree above gap"] += d > b
            counts["degree below partition"] += d < split
            counts["signed determinant above gap"] += val > b
            counts["signed permanent below gap"] += pval < b
    print(dict(counts))


def switches():
    for length in range(1, 16):
        # The nontrivial cycle count is 3 on total shift 0 and 1 otherwise.
        high_bit = [int(x.bit_count() % 3 == 0) for x in range(1 << length)]
        for i in range(length):
            for x in range(1 << length):
                if x >> i & 1:
                    high_bit[x] ^= high_bit[x ^ (1 << i)]
        degree = max(i.bit_count() for i, v in enumerate(high_bit) if v)
        assert degree == length - int(length % 3 == 0)
    print("switch lengths 1 through 15")


if __name__ == "__main__":
    tiny()
    switches()
