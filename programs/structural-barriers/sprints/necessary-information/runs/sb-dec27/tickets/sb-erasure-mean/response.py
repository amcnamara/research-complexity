"""Exact one-row score checks for completions of a fixed spanning prefix."""
from itertools import combinations_with_replacement, product
from fractions import Fraction as F
from math import comb
from counts import rank_law, span


def spectrum(prefix, k, tail):
    """Count full subsets by size with one distinguished row y and a fresh tail."""
    n = len(prefix)+1+tail
    base = [F(0)]*(n+1)
    negative = [[F(0)]*2**k for _ in range(n+1)]
    for mask in range(2**len(prefix)):
        xs = [row for i, row in enumerate(prefix) if mask >> i & 1]
        missing = k - span(xs)
        orth = [u for u in range(1, 2**k)
                if all((u & row).bit_count() % 2 == 0 for row in xs)]
        for r in range(tail+1):
            ways = comb(tail, r)
            j = r+len(xs)
            base[j] += ways*rank_law(r, missing)[missing]
            base[j+1] += ways*rank_law(r+1, missing)[missing]
            if missing:
                gain = rank_law(r, missing-1)[missing-1]-rank_law(r, missing)[missing]
                for u in orth:
                    negative[j+1][u] += ways*gain / 2**missing
    return [tuple(v/base[m] for v in negative[m]) for m in range(k, n+1)]


def replay(prefix, k, tail):
    scores = spectrum(prefix, k, tail)
    def value(a, y):
        return 1-sum(x*(-1)**((u&y).bit_count()) for u, x in enumerate(a))
    for u, x in enumerate(scores[-2]):
        if x:
            assert sum((u & row).bit_count() % 2 for row in prefix) == 1
    for y in range(2**k):
        for j, v in enumerate(prefix):
            if span(prefix[:j]+prefix[j+1:]) == k:
                continue
            ys = [prefix[i] for i in range(len(prefix)) if i != j]
            if span(ys+[y]) < k:
                assert all(value(a, y) <= value(a, y ^ v) for a in scores)
    assert all(0 <= b <= a for f, g in zip(scores, scores[1:]) for a, b in zip(f, g))
    return scores


def compare(prefix, k):
    # Directly enumerate two fresh rows and all subsets, keeping the first fresh value fixed.
    spec = replay(prefix, k, 1)
    n = len(prefix)+2
    samples = []
    for y in range(2**k):
        actual = [0]*(n+1)
        for v in range(2**k):
            rows = prefix+(y, v)
            for chosen in product((False, True), repeat=n):
                actual[sum(chosen)] += span(row for row, take in zip(rows, chosen, strict=True)
                                            if take) == k
        samples.append(actual)
    for m, a in enumerate(spec, k):
        total = sum(s[m] for s in samples)
        assert total
        for y, val in enumerate(samples):
            expected = 1-sum(x*(-1)**((u&y).bit_count()) for u, x in enumerate(a))
            assert expected == F(2**k * val[m], total)


if __name__ == "__main__":
    for prefix, k in [((1, 2, 3, 3), 2), ((1, 2, 3, 4), 3), ((1, 2, 4, 7), 3)]:
        compare(prefix, k)
    print("three direct multiset comparisons passed")
    checks = 0
    for k, limit in [(1, 5), (2, 6), (3, 5)]:
        for t in range(k, limit+1):
            for prefix in combinations_with_replacement(range(2**k), t):
                if span(prefix) == k:
                    for tail in range(3):
                        replay(prefix, k, tail)
                        checks += 1
    print("spanning prefix and tail profiles", checks)
