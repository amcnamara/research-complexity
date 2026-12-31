"""Check the two-label exchanges in original coordinates and exact mass units."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, lcm


def subsets(bank, cap):
    for n in range(cap + 1):
        for c in combinations(sorted(bank), n):
            yield frozenset(c)


def vol(n, cap):
    return sum(comb(n, k) for k in range(cap + 1))


def replay():
    # Use physical labels after permutation, keeping independent complement masks.
    m, h = 16, 4
    data = frozenset(range(m))
    masks = [frozenset(range(8)), frozenset(range(4, 12)), frozenset(range(7, 16, 2))]
    flips = [frozenset(), frozenset(range(1, m, 2)), frozenset((1, 2, 7, 11, 14))]
    p = len(masks)
    coords = [(i,) for i in range(m + p)] + list(combinations(range(m + p), 2))

    @lru_cache(None)
    def atom(j, B):
        physical = (B ^ flips[j]) | {m + j}
        return tuple(int(all(i in physical for i in term)) for term in coords)

    def diff(j, base, r, s):
        v = [atom(j, base | d) for d in (set(), {r}, {s}, {r, s})]
        return tuple(a - b - c + d for a, b, c, d in zip(*v))

    law = {}
    inactive = []
    for j, A in enumerate(masks):
        blank = list(subsets(data - A, h - 1))
        inactive.append(blank)
        for t in A:
            for T in blank:
                law[j, T | {t}] = Fraction(1, p * len(A) * len(blank))
    assert sum(law.values()) == 1
    # Track each old hit separately as a tag on its own translation.
    used = defaultdict(Fraction)
    first = defaultdict(Fraction)
    new = defaultdict(Fraction)
    delta = Fraction()
    sample = Fraction(1, p*p*m*m)
    same = opposite = checks = 0
    for i, j in permutations(range(p), 2):
        for r, s in permutations(masks[i] - masks[j], 2):
            delta += sample
            e = frozenset((r, s))
            sign = (-1) ** len((flips[i] ^ flips[j]) & e)
            same += sign == 1
            opposite += sign == -1
            ab = diff(i, frozenset(), r, s)
            outside = data - masks[j] - e
            bases = [V | {z} for z in masks[j] for V in subsets(outside, h - 3)]
            for T in inactive[i]:
                assert diff(i, T, r, s) == ab
                checks += 1
                w = sample / len(inactive[i])
                first[i, T | {r}] += w
                for t, D in [(r, T), (s, T | e)]:
                    key = (i, T | {t})
                    used[key] += w
                    new[key, (i, D)] += w
            for B in bases:
                assert diff(j, B, r, s) == tuple(sign * x for x in ab)
                checks += 1
                w = sample / len(bases)
                diag = (B, B | e)
                off = (B | {r}, B | {s})
                before, after = (diag, off) if sign == 1 else (off, diag)
                for R, D in zip(before, after):
                    key = (j, R)
                    used[key] += w
                    new[key, (j, D)] += w
    assert same and opposite
    assert sum(first.values()) == delta and sum(used.values()) == 4 * delta
    assert used.keys() <= law.keys()
    assert all(first[key] <= w and used[key] <= 164*w for key, w in law.items())
    for key, w in law.items():
        new[key, key] += 164*w - used[key]
    tags = defaultdict(Fraction)
    points = defaultdict(Fraction)
    lost = Fraction()
    for (key, dest), value in new.items():
        assert value >= 0
        tags[key] += value / 164
        points[dest] += value / 164
        if not dest[1] & masks[dest[0]]:
            lost += value / 164
    assert tags == law and lost == delta / 164
    # An integer comparison covers every output coordinate at once.
    scale = lcm(*(v.denominator for v in list(points.values()) + list(law.values())))
    errors = [0] * len(coords)
    for key in points.keys() | law.keys():
        amount = (points[key] - law.get(key, 0)) * scale
        assert amount.denominator == 1
        if amount:
            for k, x in enumerate(atom(*key)):
                errors[k] += amount.numerator * x
    assert not any(errors)
    print("ordered exchanges by sign, differences checked", same, opposite, checks)
    print("translation tags, coordinates, disjoint mass", len(tags), len(coords), lost)


if __name__ == "__main__":
    replay()
    sizes = [(h, L) for h in range(4, 49) for L in range(2, 4*h)]
    for h, L in sizes:
        assert vol(L, h-1) <= 81 * vol(L-2, h-3)
    print("volume ratios checked", len(sizes))
