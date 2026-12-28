"""Check the strict contribution using exact common-count inversion."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
from pathlib import Path
from sys import path

path.insert(0, str(Path(__file__).resolve().parent.parent / "sb-erasure-mean"))
from counts import fibers, mean


def witness(n, k, ps):
    if n == k:
        return F(0)
    d = n - k
    independent = prod(1 - F(1, 2 ** (k - i)) for i in range(k - 1))
    gap = independent / 4 * (1 - (1 - F(1, 2 ** (d + 1))) ** (len(ps) - 2))
    masks = comb(n, k) * k * d
    sizes = (k, k) + (n,) * (len(ps) - 2)
    count, real, fresh = fibers(n, k, sizes)[k - 1]
    assert count == masks and real - fresh == gap
    weight = sum(
        prod(p**k * (1-p)**d if i in pair else p**n for i, p in enumerate(ps))
        for pair in combinations(range(len(ps)), 2)
    )
    return masks * weight * gap


if __name__ == "__main__":
    for n, k, copies in [(4, 4, 2), (5, 4, 2), (6, 4, 2), (5, 4, 3)]:
        ps = (F(1, 3), F(1, 2), F(3, 4)) * copies
        lower = witness(n, k, ps)
        t, r = mean(n, k, ps)
        assert (lower == t-r == 0) if n == k else (0 < lower <= t-r)
        print(n, k, len(ps), lower, t-r, flush=True)
