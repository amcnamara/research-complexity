"""Counting checks for fixed plus adaptive inspections of the product family."""

from itertools import combinations
from math import log2


def ceiling(a, b):
    return (a+b-1)//b


def height(m):
    return (m-1).bit_length()


def split(m, k):
    """Consecutive subtree sizes at depth log2(k), keeping shallow leaves."""
    if m == 1 or k == 1:
        return [m]
    return split(m//2, k//2) + split(m - m//2, k//2)


def batch_check():
    for m in range(1, 193):
        for j in range(10):
            k = 1 << j
            sizes = split(m, k)
            assert len(sizes) == min(m, k)
            assert sum(sizes) == m and max(sizes) == ceiling(m, k)
    cases = 0
    for N in range(2, 101):
        for t in range(1, min(10, N//2)+1):
            for q in range(2, min(12, N//t)+1):
                g = t*q
                m, M = N//g, ceiling(N, g)
                for d in range(N+1):
                    if d < g:
                        low = g-d+t*(height(m+1)-1)
                        hi = g-d+t*height(M)
                        assert hi-low <= t
                    else:
                        # Number of inspected subtrees per group, unless a leaf is hit.
                        k = 1 << ((d//g).bit_length()-1)
                        assert k*g <= d < 2*k*g
                        assert ceiling(M, k) == ceiling(N, g*k)
                        low = max(0., t*log2(N/(d+t)))
                        hi = t*height(ceiling(M, k))
                    estimate = max(0, g-d) + t*log2(N/max(d, g))
                    assert estimate-t-1e-9 <= low <= hi+1e-9
                    assert hi <= estimate+2*t+1e-9
                    cases += 1
    return cases


def labels(m, start):
    if m == 1:
        return [1 << start]
    return ([((1 << m)-1) << start] + labels(m//2, start)
            + labels(m-m//2, start + m//2))


def cell_count(sizes):
    # One bucket, at most one nonzero coordinate. Every fixed label is
    # contained in a group. Include the empty word as a separate input.
    n, taps = 0, []
    for a in sizes:
        taps.extend(labels(a, n))
        n += a
    total = 0
    for d in range(len(taps)+1):
        for chosen in combinations(taps, d):
            blocks = {0: 1}
            for i in range(n):
                word = sum(((L >> i) & 1) << j for j, L in enumerate(chosen))
                blocks[word] = blocks.get(word, 0)+1
            assert len(blocks) <= d+1
            assert max(blocks.values()) >= ceiling(n+1, d+1)
            total += 1
    return total


if __name__ == "__main__":
    print("budget comparisons", batch_check())
    print("fixed subsets", sum(cell_count(s) for s in ([2, 3], [3, 3], [2, 3, 3])))
