"""Check the overlapping parity basis argument on small incidence matrices."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb


def span(columns):
    sums = {0}
    for c in columns:
        sums |= {x ^ c for x in sums}
    return sums


def rank(columns):
    return len(span(columns)).bit_length()-1


def check(cols, row_count, stats):
    n = len(cols)
    r = rank(cols)
    if n == r:
        return
    d = max(sum(c >> i & 1 for c in cols) for i in range(row_count))
    m = n-r
    assert d >= 2
    D = min(m, d-1)
    a = m//D
    stats['matrices'] += 1
    for pivot in combinations(range(n), r):
        if rank(cols[i] for i in pivot) != r:
            continue
        Y = tuple(c for i, c in enumerate(cols) if i not in pivot)
        k = rank(Y)
        stats['pivot_sets'] += 1
        bases = [B for B in combinations(range(m), k) if rank(Y[i] for i in B) == k]
        assert len(bases) * comb(k, a) >= D**a
        assert len(bases)*k >= m
        for fixed in combinations(pivot, r-k):
            if rank([cols[i] for i in fixed] + list(Y)) != r:
                continue
            assert all(rank([cols[i] for i in fixed] + [Y[j] for j in B]) == r
                       for B in bases)
            stats['extensions'] += 1
        for mask in range(1 << m):
            touched = [i for i in range(m) if mask >> i & 1]
            b = len(touched)
            assert b <= (d-1)*rank(Y[i] for i in touched)
            if b < k:
                continue
            count = sum(set(B) <= set(touched) for B in bases)
            assert count <= comb(b, k) <= 2**b
            assert count * (1 << (m-b)) <= (1 << k)*(1 << (m-k))
            stats['masks'] += 1


if __name__ == '__main__':
    counts = Counter()
    for l, bound in [(1, 9), (2, 8), (3, 6)]:
        for n in range(2, bound+1):
            for columns in combinations_with_replacement(range(1, 1 << l), n):
                check(columns, l, counts)
    print(dict(counts))
