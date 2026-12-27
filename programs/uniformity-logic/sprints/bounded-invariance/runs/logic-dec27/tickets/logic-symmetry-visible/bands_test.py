"""Check the order-offset definition on strict forward relations through size six."""

from collections import Counter
from itertools import combinations


def check(n):
    dom = range(n)
    forward = list(combinations(dom, 2))
    counts = Counter()
    degrees = {}
    for h in range(n+2):
        shape = (tuple(min(h, n-1-i) for i in dom), tuple(min(h, j) for j in dom))
        degrees.setdefault(shape, []).append(h)
    for mask in range(1 << len(forward)):
        outgoing, incoming = [0]*n, [0]*n
        for bit, (i, j) in enumerate(forward):
            if (mask >> bit) & 1:
                outgoing[i] += 1
                incoming[j] += 1
        for h in degrees.get((tuple(outgoing), tuple(incoming)), []):
            actual = {e for k, e in enumerate(forward) if (mask >> k) & 1}
            assert actual == {(i, j) for i, j in forward if j-i <= h}
            counts[h] += 1
    assert [counts[h] for h in range(n+2)] == [1]*(n+2)
    print("size, tables, uniquely determined bands", n, 1 << len(forward), len(counts))


if __name__ == "__main__":
    for size in range(1, 7):
        check(size)
