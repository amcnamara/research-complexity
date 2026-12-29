"""Exact residual on a regular family of active internal walls."""
from collections import Counter
from routing import Tree


def wall(m, density, stats):
    # Use abstract port edges for small n, with the genuine perimeter
    # lengths. One horizontal pair of height-one regions in a level-two node.
    n = 1 << m
    b, h = n**3, n*n
    tree = Tree(m, b)
    u = 8*n
    for i in range(h//4):
        for j in range(density):
            tree.edges["v", 2*b, i*u+2*j+1] = -1
    for c in range(h):
        assert tree.count((1, 0, 0), c) == -(density//4)
        assert tree.count((1, 1, 0), c) == density//4
    ends, pairs = tree.audit(stats)
    r = density % 8
    lost = (2-r//4)*r*h//8
    assert len(ends) == density*h//2
    assert len(ends)-len(pairs) == 2*lost
    return 2*lost


def physical(m, density):
    # Check scale and tile arithmetic without allocating an exponential board.
    n = 1 << m
    h, p = n*n, n**3
    assert density > 0 and 108*density <= 8*n
    assert (h//4)*(8*n) == 2*p
    assert (h//8)*(8*n) == p
    # S is the largest multiple of 36*n^4 below or equal to 2^p.
    # Its gap to 2^p is smaller than half of 2^p.
    assert (36*n**4).bit_length() <= p-1
    assert (108*n**4).bit_length() <= p-1
    assert n % 4 == 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    counts = Counter()
    for level in (2, 3):
        print("n =", 2**level, "residuals", [wall(level, d, counts) for d in range(1, 9)])
    for level in range(7, 65):
        n = 2**level
        for density in (1, 8*(n//108)):
            physical(level, density)
    print("116 physical size checks", dict(counts))
