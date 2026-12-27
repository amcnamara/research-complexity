"""Finite tests for shattering.md, no asymptotic claims."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def traces():
    samples = comparisons = 0
    for mask in range(1, 1 << 8):
        rows = [x for x in range(8) if mask >> x & 1]
        for cols in range(8):
            pats = {x & cols for x in rows}
            v = max(s.bit_count() for s in range(8)
                    if s & cols == s and len({x & s for x in rows}) == 2**s.bit_count())
            assert len(pats) <= sum(comb(cols.bit_count(), i) for i in range(v + 1))
            samples += 1
            for pat in pats:
                part = [x for x in rows if x & cols == pat]
                for j in (1, 2, 4):
                    rep = part[0] & j
                    err = sum(x & j != rep for x in part)
                    diff = sum(x & j != y & j for x, y in product(part, repeat=2))
                    assert F(diff, len(part)**2) <= 2 * F(err, len(part))
                    comparisons += 1
    return samples, comparisons


def substitutions():
    words = list(product((0, 1), repeat=3))
    trials = nonmembers = 0
    for mask in range(1, 1 << len(words)):
        family = {x for k, x in enumerate(words) if mask >> k & 1}
        for x in family:
            for i in range(3):
                y = list(x)
                y[i] ^= 1
                if not any(w[i] == y[i] for w in family):
                    continue
                permitted = all(any((w[i], w[j]) == (y[i], x[j]) for w in family)
                                for j in range(3) if j != i)
                whole = all(any((w[j], w[k]) == (y[j], y[k]) for w in family)
                            for j, k in combinations(range(3), 2))
                assert permitted == whole
                trials += 1
                nonmembers += whole and tuple(y) not in family
    assert nonmembers > 0
    return trials, nonmembers


def targets():
    graphs = stars = 0
    for n in range(2, 7):
        for g in product(*[[j for j in range(n) if j != i] for i in range(n)]):
            total = best = 0
            for marked in product((0, 1), repeat=n):
                keep = [i for i in range(n) if marked[i] and not marked[g[i]]]
                assert not set(keep).intersection(g[i] for i in keep)
                total += len(keep)
                best = max(best, len(keep))
            assert 4 * total == n * 2**n and 4 * best >= n
            stars += len(set(g)) < n
            graphs += 1
    return graphs, stars


if __name__ == "__main__":
    print("traces and label comparisons", traces())
    print("substitutions and new members of the pair closure", substitutions())
    print("graphs and repeated targets", targets())
