"""Disjoint supports for a structural ceiling on partition ranks.

The counted blocks are sets of pair indices only. No machine is specified.
"""

from projections import dimension, support_rows


def spacing(p):
    m = 3
    while 2 * (m // 3) < p:
        m *= 3
    assert 2*m <= 9*p
    assert len({0, *(pow(2, j, m) for j in range(p))}) == p+1
    return m


def pieces(n, p, m):
    left = set(range(n))
    count = 0
    for i in range(0, n, m):
        block = {i} | {i - (1 << j) for j in range(i.bit_length())}
        assert len(block) <= p+1 and block <= left
        left.difference_update(block)
        count += 1
        yield block
    assert count == (n+m-1)//m
    for i in left:
        yield {i}


def check():
    for p in range(1, 257):
        spacing(p)
    lengths = set(range(2, 257)) | {(1 << j)+d for j in range(8, 16)
                                    for d in (-1, 0, 1)}
    ranks = 0
    for n in sorted(lengths):
        p = (n-1).bit_length()
        m = spacing(p)
        blocks = list(pieces(n, p, m))
        assert sum(map(len, blocks)) == n
        assert all(1 <= len(s) <= p+1 for s in blocks)
        if n <= 2048:
            rows = support_rows(n)
            extra = 0
            for s in blocks:
                mask = sum(1 << i for i in s)
                extra += dimension(rows[i] & ~mask for i in s)
            assert extra <= n - (n+m-1)//m
            ranks += 1
    print("256 digit lengths,", len(lengths), "partitions,",
          ranks, "rank sums")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    check()
