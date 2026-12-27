"""Finite tests for splitting masks and counting distinct edits of projected rows."""
from collections import Counter
from itertools import combinations, product
from math import comb, log2
from random import Random


def split(bits, width, cap, stats):
    """Local subsets wired to the low bits, with one final piece per block."""
    charged = 0
    types = 1
    out = []
    for base in range(0, len(bits), width):
        block = bits[base:base+width]
        i = 0
        while i < len(block):
            j = i
            count = 0
            while j < len(block) and comb(j+1-i, count+block[j]) <= cap:
                count += block[j]
                j += 1
            assert i < j
            subset = {x for x in range(i, j) if block[x]}
            assert len(subset) == count
            cost = comb(j-i, count)
            assert cost <= cap
            types *= cost
            if j != len(block):
                assert cost*width > cap
                assert comb(j+1-i, count+block[j]) <= (j-i+1)*cost
                charged += 1
            out.extend(int(x in subset) for x in range(i, j))
            i = j
    assert tuple(out) == bits
    assert cap**charged <= types*width**charged
    assert types <= comb(len(bits), sum(bits))
    stats['rows'] += 1
    stats['charged'] += charged
    return comb(len(bits), sum(bits))


def row_tests(stats):
    for n in range(1, 11):
        for mask in product(range(2), repeat=n):
            for cap in (1, 2, 4, 8, 16):
                split(mask, n, cap, stats)
    rng = Random(97)
    for _ in range(150):
        q = 256
        sizes = [rng.randrange(q+1) for _ in range(8)]
        types = 1
        for h in sizes:
            bits = [1]*h + [0]*(q-h)
            rng.shuffle(bits)
            types *= split(tuple(bits), 64, 1 << 17, stats)
        assert types <= comb(len(sizes)*q, sum(sizes))
        stats['profiles'] += 1
    # A mask with many changes can use one bit of logic.
    for h in (0, 1, q//2, q-1, q):
        assert comb(q, h) == comb(q, q-h)
    assert comb(q, q//2) > 2**(q-10)


def edits(stats):
    # Sixteen seeds per model on 32 chunks of two letters, two high-bit conventions.
    rows = set()
    for seed in range(16):
        for linear in ((1, 2), (3, 5)):
            row = 0
            for i in range(64):
                u, x = divmod(i, 2)
                idx = 2*x + (u & linear[x]).bit_count() % 2
                row |= ((seed >> idx) & 1) << i
            rows.add(row)
    assert min((a ^ b).bit_count() for a, b in combinations(rows, 2)) >= 8
    for support in ((0, 1, 2, 3), (0, 7, 14, 31)):
        slots = [2*i+x for i in support for x in (0,1)]
        words = set()
        for size in range(4):
            for positions in combinations(slots, size):
                mask = sum(1 << i for i in positions)
                for row in rows:
                    assert row ^ mask not in words
                    words.add(row ^ mask)
        assert len(words) == len(rows)*sum(comb(len(slots), k) for k in range(4))
        stats['distinct_per_support_total'] += len(words)


def rounding(stats):
    assert 0.1*log2(330*2.719) + 2**-16 < 0.99
    for b in (9, 10, 13, 16, 31):
        for n in range(1000, 2401, 8):
            # S = floor(2^(n/b)) by integer comparisons.
            lo, hi = 0, 1 << (1+n//b)
            while hi-lo > 1:
                mid = (lo+hi)//2
                if mid**b <= (1 << n):
                    lo = mid
                else:
                    hi = mid
            s = lo
            length = (s-1).bit_length()
            total = s*length
            q = 1 << ((total.bit_length()-1)//2-8)
            k = (33*total + q - 1)//q
            assert total < q*q*2**18 and q*q*2**16 <= total
            assert 33*total <= k*q < 33*total + q
            assert (1 << (n-1)) > q**3*(2*k*q + 33*total)
            stats['lengths'] += 1


if __name__ == '__main__':
    counts = Counter()
    row_tests(counts)
    edits(counts)
    rounding(counts)
    print(dict(sorted(counts.items())))
