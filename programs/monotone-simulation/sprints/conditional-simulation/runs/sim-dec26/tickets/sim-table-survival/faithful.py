"""Exact local checks for faithful.md. No circuit search."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def subsets(s, n):
    return tuple(map(frozenset, combinations(s, n)))


def mask_prob(mask, n, rate):
    return rate ** len(mask) * (1 - rate) ** (n - len(mask))


def groups(d, rate):
    # Average over all masks and low high-sets, including ties between hits.
    sites = frozenset(range(2 * d))
    lows = subsets(sites, d)
    after, missed = Counter(), Counter()
    for x in lows:
        for i in range(d + 1):
            for hit in subsets(sites - x, i):
                prob = mask_prob(hit, d, rate) / len(lows)
                if not hit:
                    missed[x] += prob
                else:
                    for a in hit:
                        after[x | {a}] += prob / i
    rho = 1 - (1 - rate) ** d
    assert set(after.values()) == {rho / comb(2 * d, d + 1)}
    assert set(missed.values()) == {(1 - rho) / len(lows)}
    for bit in (0, 1):
        sets = subsets(sites, d + bit)
        for s in range(2 * d + 1):
            block = frozenset(range(s))
            ok = sum((1 - rate) ** len(block - x) for x in sets) / len(sets)
            assert ok <= (1 - rate / 3) ** s
        for x in sets:
            for n in range(d - bit + 1):
                for hit in subsets(sites - x, n):
                    rails = (len(x) > d, len(sites - x - hit) >= d)
                    assert all((not b or i == 1 - bit) for i, b in enumerate(rails))
                    assert any(rails) == bool(bit or not hit)
    return rho


def labels(n, j, g, d, rate):
    rho = groups(d, rate)
    m = n - j
    pred = defaultdict(Counter)
    low = subsets(range(n), j)
    fail = Q(0)
    for x in low:
        for i in range(m + 1):
            for hit in subsets(set(range(n)) - x, i):
                weight = mask_prob(hit, m, rho) / len(low)
                if i < g:
                    fail += weight
                else:
                    for changed in subsets(hit, g):
                        pred[x | changed][x] += weight / comb(i, g)
    assert len(pred) == comb(n, j + g)
    for counts in pred.values():
        assert len(counts) == comb(j + g, g)
        assert len(set(counts.values())) == 1
    assert fail + sum(sum(c.values()) for c in pred.values()) == 1
    ratio = (1 - rate) ** (-d) - 1
    assert fail == (1 - rate) ** (d * m) * sum(
        comb(m, i) * ratio ** i for i in range(g))
    return sum(map(len, pred.values()))


if __name__ == "__main__":
    trials = list(product((3, 4), (Q(1, 5), Q(2, 3)), (1, 2, 3)))
    pairs = sum(labels(7, 3, g, d, b) for d, b, g in trials)
    print(len(trials), "parameter choices,", pairs, "upper/lower label pairs")
