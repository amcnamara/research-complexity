"""Finite tests for reweighting with side comparisons."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod


def falling(t, r):
    return prod(t-i for i in range(r))


def sample(t, n, length, ones):
    return F(falling(t, ones)*falling(n-t, length-ones), falling(n, length))


def order(values):
    ranks = sorted(set(values))
    return tuple(ranks.index(x) for x in values)


def restrict(event, keep):
    bits, keys = event
    return tuple(bits[i] for i in keep), order(tuple(keys[i] for i in keep))


def tables(n, s, k, lam):
    # A signed *formula*, with positivity checked on the actual local atoms.
    result = []
    for length in range(k+1):
        law = defaultdict(F)
        for bits in product((0, 1), repeat=length):
            positive = sample(s, n, length, sum(bits))
            negative = sample(-s, n, length, sum(bits))
            mass = (positive + lam*negative)/(1+lam)
            assert mass > 0
            # Each bit chooses a key 0 or 1 above it. Erase the numerical
            # values and keep only comparisons, including equalities.
            for noise in product((0, 1), repeat=length):
                key = order(tuple(b+r for b, r in zip(bits, noise)))
                law[bits, key] += mass / 2**length
        assert sum(law.values()) == 1
        result.append(dict(law))
    return result


def check_restrictions(laws):
    count = 0
    for length in range(1, len(laws)):
        for drop in range(length):
            keep = [j for j in range(length) if j != drop]
            out = defaultdict(F)
            for e, p in laws[length].items():
                out[restrict(e, keep)] += p
            assert dict(out) == laws[length-1]
            count += 1
    return count


def extra(laws, length, add):
    # Keep all comparisons when projecting. The new names are distinct.
    out = defaultdict(F)
    for e, p in laws[length+add].items():
        if all(e[0][length:]):
            out[restrict(e, range(length))] += p
    return out


def width(laws, n, length):
    more = extra(laws, length, 1)
    return {e: sum(e[0])*p + (n-length)*more[e]
            for e, p in laws[length].items()}


def bias_test():
    n, s, k = 10, 5, 5
    lam = F(1, 1024)
    laws = tables(n, s, k, lam)
    deletions = check_restrictions(laws)
    tilted = []
    normalizer = s + width(laws, n, 0)[(), ()]
    for length in range(k):
        u = width(laws, n, length)
        tilted.append({e: (s*p+u[e])/normalizer for e, p in laws[length].items()})
    assert tilted == tables(n, s, k-1, F(0))
    deletions += check_restrictions(tilted)
    cases = 0
    means = set()
    for length in range(k-1):
        one = extra(laws, length, 1)
        two = extra(laws, length, 2)
        old = width(laws, n, length)
        new = width(tilted, n, length)
        for e, p in laws[length].items():
            r, m = sum(e[0]), n-length
            second = r*r*p + (2*r+1)*m*one[e] + m*(m-1)*two[e]
            assert second == s*s*p
            assert new[e] == s*tilted[length][e]
            means.add(old[e]/p)
            cases += 1
    assert min(means) < s < max(means)
    return cases, deletions, len(means), min(means), max(means)


if __name__ == "__main__":
    print("cylinders, deletion maps, distinct means, min and max", bias_test())
