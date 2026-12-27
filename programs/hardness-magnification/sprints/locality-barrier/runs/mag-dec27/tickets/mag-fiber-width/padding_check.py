"""Finite checks for the prefix obstruction. No asymptotic inference from samples."""
from collections import Counter
from itertools import combinations
from math import ceil, comb, e, lgamma, log, log2


def subspace(rows):
    span = {0}
    for row in rows:
        span |= {v ^ row for v in span}
    return span


def block_check(width, count, k):
    # The last block is the componentwise sum of the others.
    n = width * (count - 1)
    blocks = [[1 << (i * width + j) for j in range(width)]
              for i in range(count - 1)]
    blocks.append([sum(block[j] for block in blocks) for j in range(width)])
    assert 2 * k <= count - 1
    for subset in combinations(range(count), count - 1):
        assert len(subspace(sum((blocks[i] for i in subset), []))) == 1 << n
    supports = {}
    for size in range(1, k + 1):
        for subset in combinations(range(count), size):
            span = subspace(sum((blocks[i] for i in subset), []))
            for mask in span - {0}:
                supports.setdefault(mask, set(subset))
    flags = []
    for x in range(1 << n):
        flags.append(sum(1 << i for i, rows in enumerate(blocks)
                         if all((x & row).bit_count() % 2 == ((i >> j) & 1)
                                for j, row in enumerate(rows))))
    checks = 0
    for mask in range(1, 1 << n):
        keep = list(set(range(count)) - supports.get(mask, set()))
        assert len(keep) >= count - k
        for answer in range(2):
            cell = [pattern for x, pattern in enumerate(flags)
                    if (x & mask).bit_count() % 2 == answer]
            # Every k-subset of the surviving flags is jointly independent.
            for subset in combinations(keep, k):
                selection = sum(1 << i for i in subset)
                hits = sum((pattern & selection) == selection for pattern in cell)
                assert hits * (1 << (k * width)) == len(cell)
                assert mask not in subspace(sum((blocks[i] for i in subset), []))
                checks += 1
            retain = sum(1 << i for i in keep)
            # Compare exact scaled centered moment with the singleton bound.
            frequencies = Counter(pattern & retain for pattern in cell)
            moment = sum(freq * ((bits.bit_count() << width) - len(keep))**k
                         for bits, freq in frequencies.items())
            bound = sum(comb(len(keep), j) * j**k * (1 << (width * (k-j)))
                        for j in range(1, k//2 + 1))
            assert moment <= len(cell) * bound
    print(f"a={width}, M={count}, k={k}, leaves={2*((1 << n)-1)}, "
          f"joint tests={checks}")


def ledger(w):
    m = 1 << w
    r = 2*w - 1
    k = 2*(w//4)
    u = k//2
    a = 3*w//2 - 2*ceil(log2(w))
    size = 1 << (3*w//2)
    threshold = w**3//8
    mu = size >> a
    assert 2 <= a <= r and w*w <= mu < 4*w*w
    assert k * (1 + m//(32*r)) <= m//8
    assert 8*w*w + (3*w//2 + 1)*threshold <= w**4
    assert w - 3 + (3*w*m//8 + m - 3*(2*w*m)//4) < 0
    assert threshold * log2(e*mu/threshold) <= -4*w
    assert lgamma(4*w+1)/log(2) >= 4*w
    assert k <= w*w/4
    worst_log_tail = log2(u) + u*log2(8*e*u/(w*w))
    worst_log_list = 3*w - a*k
    assert max(worst_log_tail, worst_log_list) + 1 < -w
    print(f"w={w}, log_m moment term <= {worst_log_tail/w:.4f}, "
          f"log_m list term <= {worst_log_list/w:.4f}")


if __name__ == "__main__":
    block_check(2, 6, 2)
    block_check(1, 10, 4)
    for w in (256, 512, 1024, 4096, 16384):
        ledger(w)
