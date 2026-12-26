"""Finite controls for agreeing on exposures while changing rank tables."""
from itertools import product


def sub(x, y):
    return x & y == x


def even_cycle(x, n):
    # A missing edge breaks the cycle into runs of present edges.
    # Check the component parities from the missing edge indices.
    absent = [i for i in range(n) if not (x >> i & 1)]
    return not absent or all((i - j) % 2 == 0
                             for i, j in zip(absent, absent[1:] + absent[:1]))


def check(n=8, w=3):
    words = range(1 << n)
    band = [x.bit_count() // w for x in words]
    edges = [(x, x | (1 << i)) for x in words for i in range(n)
             if not x >> i & 1]
    even = sum(1 << i for i in range(0, n, 2))
    odd = (1 << n) - 1 - even
    f = [int(even_cycle(x, n)) for x in words]
    assert all(f[x] == (sub(even, x) or sub(odd, x)) for x in words)
    tests = free = separated = 0
    # Two one-bit labels, two possible selectors, four filler bits.
    # Read the table on the layer of weight 4.
    tables = list(product((2, 3), repeat=2))
    entries = [[int(any(sub((1 << a) | (1 << t[a]), x) for a in (0, 1)))
                for x in words] for t in tables]
    # One high, one low, permitting either to be absent.
    for high, low in product([None, *range(0, 1 << n, 7)],
                             [None, *range(0, 1 << n, 9)]):
        if (high is not None and low is not None and
                band[high] == band[low] and sub(high, low)):
            continue
        up = [high is not None and band[high] == band[x] and sub(high, x)
              for x in words]
        down = [low is not None and band[low] == band[x] and sub(x, low)
                for x in words]
        assert not any(a and b for a, b in zip(up, down, strict=True))
        # Can every label and selector be read with some free filler?
        flexible = all(any(not up[x] and not down[x] and x.bit_count() == 4 and
                           x & 15 == (1 << a) | (1 << b) for x in words)
                       for a in (0, 1) for b in (2, 3))
        free += flexible
        ranks = set()
        for row in entries:
            rank = tuple(2*band[x] + int(up[x] or (
                band[x] == 1 and not down[x] and row[x])) for x in words)
            if high is not None:
                assert rank[high] % 2
            if low is not None:
                assert not rank[low] % 2
            score = [2*r + y for r, y in zip(rank, f, strict=True)]
            assert all(rank[x] <= rank[y] and score[x] <= score[y] for x, y in edges)
            ranks.add(rank)
            tests += 1
        if flexible:
            assert len(ranks) == len(tables)
        separated += len(ranks) == len(tables)
    print("rank assignments", tests, "free histories", free,
          "histories with distinct tables", separated)


if __name__ == "__main__":
    check()
