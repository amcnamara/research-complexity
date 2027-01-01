"""Exact controls for the contact bounds. Run with Python 3.12+."""

from itertools import combinations, permutations, product
from math import comb


def loss(mask, word):
    s, t, v = word
    j = (mask & v).bit_count()
    return t * (1 - s) + (s - t) * j + j * (j - 1) // 2


def pivot_check(r):
    """The KERNEL exchange list with individual triangular witnesses."""
    base = (1 << r) - 1
    out = (1 << (3*r)) - 1 - base
    left = [1 << i for i in range(r)]
    right = [1 << i for i in range(r, 3*r)]
    removed = [x+y for x, y in combinations(left, 2)]
    added = [x+y for x, y in combinations(right, 2)]
    table = [(base, (0, 1, 0))]
    table.extend((base-i+j, (0, 1, i+out-j)) for i, j in product(left, right))
    table.extend((base-a+added[0], (0, 1, a)) for a in removed)
    table.extend((base-removed[0]+b, (0, 0, b)) for b in added[1:])
    d = comb(3*r, 2)
    assert len(table) == d
    for i, (mask, word) in enumerate(table):
        assert mask.bit_count() == r and loss(mask, word) == 1
        assert all(loss(old, word) == 0 for old, _ in table[:i])
    return d * (d+1) // 2


def simplex_check():
    """All ties, losers and words on a tetrahedral face with a physical sort body.

    The rows are uniform on each nonempty sublist plus two mixed probes.
    Quantities are scaled by the total mass before normalization.
    """
    masks = [3 + (1 << i) for i in range(2, 6)]
    rows = list(product(range(2), repeat=4))[1:]
    rows += [(1, 1 << 80, 2, 1), (5, 2, 5, 7)]
    orders = list(permutations(range(4)))
    # An actual contact term equals a gap in sorted masses times a prefix sum
    # of pure losses. This cancels the center's denominator with its weight.
    cases = []
    for w in rows:
        dec = sorted(w, reverse=True) + [0]
        gaps = [dec[i]-dec[i+1] for i in range(4)]
        assert all(x >= 0 for x in gaps)
        assert sum((i+1)*gap for i, gap in enumerate(gaps)) == sum(w)
        for order in orders:
            deficit = sum((4-i)*(dec[i]-w[j]) for i, j in enumerate(order))
            assert deficit >= 0
            assert (deficit == 0) == ([w[j] for j in order] == dec[:-1])
            cases.append((w, gaps, order, deficit))

    # e=1/1024. Even the least positive integer deficit times L*e
    # dominates both unnormalized target and contact completion.
    dilation = 1024 * 6 * max(map(sum, rows))
    tied = over = under = total = 0
    for word in product(range(2), range(2), range(1 << 9)):
        vals = [loss(mask, word) for mask in masks]
        assert min(vals) >= 0 and max(vals) <= 6
        for w, gaps, order, deficit in cases:
            m = sum(w[j]*vals[j] for j in range(4))
            d = prefix = 0
            for gap, j in zip(gaps, order):
                prefix += vals[j]
                d += gap*prefix
            t = dilation*deficit
            if not t:
                assert d == m
                tied += 1
            else:
                over += d > m
                under += d < m
            rem = 1024*(m-d)+t
            assert 0 <= rem <= 2*(m+t)
            total += 1
    assert over and under
    print(f"{total} entries, {tied} contacts, {over} high and {under} low off contact")


if __name__ == "__main__":
    print(sum(pivot_check(r) for r in range(3, 13)), "triangular checks")
    simplex_check()
