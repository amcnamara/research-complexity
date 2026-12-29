"""Finite incidence and probability tests for the restricted lower bound."""
from itertools import combinations
from math import comb, isqrt
from counts import parts
from images import dimension


def switches():
    # All partitions of six vertices. Both disjoint and interleaved blocks
    # occur. The projected odd direction is represented by the high bit.
    edges = tuple(combinations(range(3), 2)) + tuple(combinations(range(3, 6), 2))
    edges += ((0, 3), (1, 4), (2, 5))
    all_cuts = {}
    for block in set().union(*parts(6)):
        cross = sum(1 << j for j, e in enumerate(edges) if len(set(e) & block) == 1)
        all_cuts[block] = cross
    for mask in range(1 << len(edges)):
        # Enumerate all subsets of active marginal changes. Internal
        # changes project away. The total bit is independent.
        changes = [j for j in range(1 << len(edges)) if j & ~mask == 0]
        for block, cross in all_cuts.items():
            y = {(a << len(edges)) | (x & cross) for a in (0, 1) for x in changes}
            assert dimension(y) == 1 + (mask & cross).bit_count()
    count = 0
    for part in parts(6):
        m = len(part)
        for c in part:
            degree = all_cuts[c].bit_count()
            if not degree:
                continue
            blue = [k for k in range(1 << m) if not k >> part.index(c) & 1]
            def opposite(k):
                return sum((all_cuts[c] & all_cuts[d]).bit_count()
                           for j, d in enumerate(part) if k >> j & 1)
            assert 3 * sum(4 * opposite(k) >= degree for k in blue) >= len(blue)
            count += 1
    print("boundary images, block coloring checks", len(all_cuts) * (1 << len(edges)), count)


def tails():
    checked = 0
    for n in range(1, 401):
        mass = 1 << n
        row = [comb(n, i) for i in range(n + 1)]
        assert sum(x * (2 * i - n)**2 for i, x in enumerate(row)) == n * mass
        assert sum(x * (2 * i - n)**4 for i, x in enumerate(row)) == (3*n*n - 2*n) * mass
        assert 24 * sum(x for i, x in enumerate(row)
                        if 2*i > n and 2 * (2*i-n)**2 >= n) >= mass
        # For an interval of b+1 integers the maximum is at the center.
        for b in range(n):
            start = (n - b) // 2
            missed = mass - sum(row[start:start+b+1])
            # Exact ceiling of 64(1+b/(2 sqrt(n)))^2.
            radical = 4096 * b * b * n
            root = isqrt(radical)
            d = 64 + (16 * b * b + root + (root * root < radical) + n - 1) // n
            if n < 2 * d:
                assert missed >= 1
            else:
                assert 24**d * missed >= mass
            checked += 1
    print("binomial widths and moments", checked)


if __name__ == "__main__":
    switches()
    tails()
