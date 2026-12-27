"""Check the counting bound for padded indexing. No machine is simulated."""

from math import log2


def partitions(groups, x):
    """Place x in an existing class or its own class in creation order."""
    if x < 0:
        yield groups
        return
    for i, group in enumerate(groups):
        yield from partitions(groups[:i] + [group + [x]] + groups[i + 1:], x - 1)
    yield from partitions(groups + [[x]], x - 1)


def check(groups, m):
    held = 0
    entropy = 0
    n = 2**m
    for group in groups:
        fixed = sum(len({(x >> j) & 1 for x in group}) == 1 for j in range(m))
        assert len(group) <= 2 ** (m - fixed)
        held += fixed * len(group)
        entropy += len(group) * (m - log2(len(group))) / n
    assert held / n <= entropy + 1e-12
    assert entropy <= log2(len(groups)) + 1e-12
    return held


if __name__ == "__main__":
    for count, groups in enumerate(partitions([], 7), 1):
        check(groups, 3)
    assert count == 4140
    for m in range(1, 5):
        for d in range(m + 1):
            groups = [list(range(i, 2**m, 2**d)) for i in range(2**d)]
            assert check(groups, m) == d * 2**m
    print(count, "partitions and 14 projections passed")
