"""Finite check of reserve enlargement on all predicates of fixed weight."""
from itertools import combinations
from math import comb


def subsets(universe, t):
    return [sum(xs) for xs in combinations(
        (1 << i for i in range(universe.bit_length()) if (1 << i) & universe), t)]


def test(n, q, t, k, odds):
    # A uniform k-set is the hidden set. Each reserve position has
    # probability 1/(1+odds). Compare integer masses before normalization.
    all_bits = (1 << n) - 1
    words = subsets(all_bits, q)
    images = subsets(all_bits, k)
    weight = [odds ** (n - r.bit_count()) for r in range(1 << n)]
    candidates = [subsets(x, t) for x in range(1 << n)]
    assert sum(weight) == (1 + odds) ** n
    codes = ties = witnesses = 0
    for predicate in range(1 << len(words)):
        accepted = [z for j, z in enumerate(words) if (predicate >> j) & 1]
        forced = {}
        for full in range(1 << n):
            opts = [z for z in accepted if not z & ~full]
            if opts:
                core = all_bits
                for z in opts:
                    core &= z
                forced[full] = core, opts[0]
        touched = set()
        direct = 0
        for r in range(1 << n):
            for s in images:
                count = 0
                for add in candidates[s & ~r]:
                    full = r | add
                    if full not in forced:
                        continue
                    core, canonical = forced[full]
                    if add & ~core:
                        continue
                    count += 1
                    assert add in candidates[canonical]
                    assert full & ~add == r
                    assert weight[r] == weight[full] * odds ** t
                    code = (full, candidates[canonical].index(add), s)
                    assert code not in touched
                    touched.add(code)
                ties += count > 1
                witnesses += count > 0
                direct += weight[r] * count
        reverse = sum(weight[full] * odds ** t * comb(core.bit_count(), t)
                      * comb(n - t, k - t) for full, (core, _) in forced.items())
        assert direct == reverse
        assert direct * n ** t <= (
            sum(weight) * len(images) * comb(q, t) * (odds * k) ** t)
        codes += len(touched)
    return 1 << len(words), codes, witnesses, ties


if __name__ == "__main__":
    totals = [0] * 4
    for case in [(4, 2, 1, 2, 2), (5, 2, 2, 3, 3), (5, 3, 2, 4, 4),
                 (5, 3, 3, 4, 2)]:
        row = test(*case)
        totals = [a + b for a, b in zip(totals, row)]
    assert totals[-1] > 0
    print("predicates, codes, positive events, multiple choices:", *totals)
