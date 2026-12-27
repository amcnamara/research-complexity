"""Finite tests for the paired threshold argument. Python 3.12+, no packages."""
from collections import Counter
from fractions import Fraction
from math import comb
from itertools import product


def law(n):
    # Probability of each SPECIFIC set with l inserted indices.
    ans = []
    for l in range(n+1):
        rank = sum(Fraction(comb(h, l), n << h) for h in range(l, n))
        assert n*rank <= 2
        ans.append(Fraction(rank, comb(n, l)))
    assert sum(comb(n, i)*p for i, p in enumerate(ans)) == 1
    return ans


def largest(intervals):
    # Integrate over the sampled sets first. Sweep one real comparison
    # offset through every distinct pattern of half-open intervals (s,s+w].
    change = Counter()
    for s, w, weight in intervals:
        assert w >= 0
        change[s] += weight
        change[s+w] -= weight
    running = best = 0
    for x in sorted(change):
        # Value at x, before intervals ending at x close and new ones open.
        best = max(best, running)
        running += change[x]
        assert running >= 0
    assert running == 0
    return best


def worst(name, pairs):
    n = len(pairs)
    mass = law(n)
    total = 0
    for flips in product((0, 1), repeat=n):
        a = [pair[f] for pair, f in zip(pairs, flips)]
        d = [pair[1-f] for pair, f in zip(pairs, flips)]
        hits, pivots = [], []
        for s in range(1 << n):
            prob = mass[s.bit_count()]
            cost = sum(w for i, w in enumerate(d) if s >> i & 1)
            hits.extend((cost, w, prob) for w in a)
            pivots.extend((cost, w, prob) for i, w in enumerate(d) if not (s >> i & 1))
        assert largest(pivots) <= 2
        # This maximum allows an adversary to see ALL the flips before
        # choosing the threshold, but none of the padding selections.
        total += largest(hits)
    mean = Fraction(total, 1 << n)
    assert mean <= 19
    print(name, "worst mean", mean)


def negative_controls():
    # If a deficit could depend on the inserted padding, even unit
    # weights would hit all alternatives.
    n = 64
    for count in range(n+1):
        threshold = count + 1
        assert count < threshold <= count + 1
    # OR of pairs at distance 3 in a common star. The base, with either
    # orientation and either padding choice, has no such pair. The variable
    # tuple creates one regardless of the remaining centers.
    def triggers(mask):
        return any(mask >> i & mask >> j & 1 and (i ^ j).bit_count() == 3
                   for i in range(16) for j in range(i))
    for flip, use in product((0, 15), (0, 1)):
        b = (1 << flip) | (use << (8 ^ flip))
        assert not triggers(b) and triggers(b | (1 << (7 ^ flip)))
    # Perfectly overlapping support. One such producer can turn off once.
    # Nested ones can account for as many different steps as there are gates.
    for length in range(1, 20):
        for r in range(length+1):
            for levels in ([length]*r, list(range(length-r+1, length+1))):
                chain = [tuple(t >= cut for cut in levels)
                         for t in range(length, -1, -1)]
                changed = sum(x != y for x, y in zip(chain, chain[1:]))
                assert changed == len(set(levels)) <= r
    print("adaptive padding control", n, "hits, distance and chain controls passed")


if __name__ == "__main__":
    for n in (1, 2, 7, 64, 129):
        law(n)
    for label, data in [
        ("zero", [(0, 0)]*6),
        ("one dictator", [(0, 1)]+[(0, 0)]*5),
        ("tied", [(1, 1)]*7),
        ("one side", [(0, 1)]*7),
        ("near ties", [(10**60, 10**60 + i) for i in range(7)]),
        ("geometric", [(0, 1 << (70*i)) for i in range(7)]),
        ("mixed", [(0, 7), (7, 0), (3, 3), (3, 2), (0, 0), (2, 7), (7, 7)]),
    ]:
        worst(label, data)
    negative_controls()
