"""Integer and fraction controls for the dimension tradeoff."""

from fractions import Fraction as F
from itertools import product
from math import comb


def score(label, primed, price, w, x, z, t):
    return 2*label*price-label*label*w+primed*(label*x+t-z)


def test(q, ell):
    labels = range(1, q+1)
    strings = list(product(labels, repeat=ell))
    blocks = list(product(labels, (0, 1), labels, (0, 1)))
    M = 10*q*(ell+2)
    pairs = 0
    for a, b in product(strings, repeat=2):
        # Check the displayed strict exposure for all off-diagonals and
        # the chosen bad graph ray for each diagonal.
        j = next((i for i in range(ell) if a[i] != b[i]), None)
        p = -ell-2 if j is None else 0
        w = 1 if j is None else M
        guard = -1-p
        for i, (l, r) in enumerate(zip(a, b)):
            x = 4*(ell+2)*(1 if l < r else -1) if i == j else 0
            t, z = -(l+r)*x//2, -ell-1 if i == j else 1
            guard -= z
            for m, direction in [(l, 1), (r, -1)]:
                for k, primed in product(labels, [0, 1]):
                    val = score(k, primed, m*w, w, direction*x, z, direction*t)
                    assert val <= m*m*w
                    assert (val == m*m*w) == (k == m and not primed)
        assert guard == 1
        pairs += 1
    # For every block endpoint tuple, not just the actual sum vertices,
    # the matching deficit is integral and vanishes exactly as specified.
    for l, j, r, k in blocks:
        for x in labels:
            gap = 2*x*x-score(l, j, x, 1, 0, 1, 0)-score(r, k, x, 1, 0, 1, 0)
            assert gap == (l-x)**2+(r-x)**2+j+k
            assert (gap == 0) == (l == r == x and not (j or k))
    for i in range(8, 8*q+1):
        y = F(i, 8)
        chord = max((2*j+1)*y-j*(j+1) for j in range(1, q))
        envelope = max(2*j*y-j*j for j in labels)
        assert chord >= y*y >= envelope
        assert (chord == envelope) == (y.denominator == 1)
    # Each possible binary pattern of blocks having a nonzero minimum
    # matching deficit must give the same outcome for every group count.
    for count in range(1, ell+1):
        for missing in product((0, 1), repeat=ell):
            sizes = [sum(missing[j::count]) for j in range(count)]
            assert (sum(sizes) >= 1) == any(missing)
        upper = count*q**((ell+count-1)//count)
        assert sum(comb(upper, j) for j in range(1, count+1)) >= q**ell
    print("Labels, blocks, string pairs, block endpoint tuples:", q, ell, pairs, len(blocks))


if __name__ == "__main__":
    for parameters in ((2, 6), (3, 4), (5, 3), (8, 2)):
        test(*parameters)
