"""Exact signed injection and exposure counts for the cut selector."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def signed_table(h):
    """Build the law using all proper subsets, not the centered formula."""
    holes = range(h - 1)
    out = Counter()
    for j in range(h):
        for fixed in combinations(range(h), j):
            other = [i for i in range(h) if i not in fixed]
            weight = F(
                (-1) ** (h - 1 - j) * factorial(h - 1 - j),
                factorial(h - 1) * (h - 1) ** (h - j),
            )
            for chosen in permutations(holes, j):
                for default in product(holes, repeat=h - j):
                    vals = [0] * h
                    for i, value in zip(
                        fixed + tuple(other), chosen + default, strict=True
                    ):
                        vals[i] = value
                    out[tuple(vals)] += weight
    assert sum(out.values()) == 1
    for i in range(h):
        marginal = Counter()
        for assignment, w in out.items():
            marginal[assignment[:i] + assignment[i + 1 :]] += w
        assert all(
            w == (F(1, factorial(h - 1)) if len(set(x)) == h - 1 else 0)
            for x, w in marginal.items()
        )
    return out


def check(h):
    m, r = h - 1, h - 2
    holes = range(m)
    law = signed_table(h)
    coll = {x[2:]: w for x, w in law.items() if x[0] == x[1] == 0 and w}
    # Include every subset, even noninterval restrictions.
    masks = [
        tuple(int(i in subset) for i in holes)
        for k in range(m + 1)
        for subset in combinations(holes, k)
    ]
    tests = 0
    high = F(0)
    for fs in product(masks, repeat=r):
        vals = [[m * a - sum(f) for a in f] for f in fs]
        total = pinned = 0
        for x in permutations(holes, r):
            term = prod(row[j] for row, j in zip(vals, x, strict=True))
            total += term
            if 0 not in x:
                pinned += term
        reduced = F(2 * m * pinned - total, m ** (r + 2) * factorial(m))
        direct = sum(
            w
            for x, w in coll.items()
            if all(row[j] for row, j in zip(fs, x, strict=True))
        )
        assert reduced == direct
        assert F(abs(total), m**r * factorial(m)) <= F(1, 2**r)
        assert F(pinned, m**r * factorial(r)) ** 2 <= F(m, 4 * r) ** r
        high = max(high, abs(reduced))
        tests += 1
    if m % 2 == 0:
        half = sum(w for x, w in coll.items() if all(j < m // 2 for j in x))
        assert abs(half) == F(2, 2**r * m**2)
    print("rows, tests, largest absolute pair value", h, tests, high)


def exposure():
    # Ordered choices make the pinned pair different from two arbitrary hits.
    tests = 0
    for h in range(3, 6):
        for n in range(2 * h, 2 * h + 3):
            draws = list(permutations(range(n), h))
            for q in range(h, n + 1):
                count = sum(x[:2] == (0, 1) and max(x) < q for x in draws)
                assert F(count, len(draws)) == F(
                    comb(q - 2, h - 2), n * (n - 1) * comb(n - 2, h - 2)
                )
                tests += 1
    for b in range(1, 100):
        seq = [F(comb(q, b), 2 ** (q - b)) for q in range(b, 4 * b + 1)]
        assert max(seq) == seq[b] == seq[b - 1]
    print("ordered exposure checks, peaks", tests, 99)


if __name__ == "__main__":
    for size in range(3, 6):
        check(size)
    exposure()
