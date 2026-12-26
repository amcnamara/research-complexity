"""Exact, small parameter tests for projection.md.  Python 3 standard library."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial


def subsets(seq, n=None):
    if n is None:
        for k in range(len(seq) + 1):
            yield from subsets(seq, k)
    else:
        yield from map(frozenset, combinations(seq, n))


def disintegrate(d):
    """A live slot and d other highs, before learning the input bit."""
    group = tuple(range(2 * d))
    for bit in (0, 1):
        joint = Counter()
        for live in group:
            for fixed in subsets(tuple(i for i in group if i != live), d):
                highs = fixed | {live} if bit else fixed
                joint[highs, live] += 1
        total = sum(joint.values())
        for highs in subsets(group, d + bit):
            eligible = [i for i in group if (i in highs) == bool(bit)]
            assert sum(joint[highs, i] for i in eligible) * comb(2*d, d+bit) == total
            for i in eligible:
                assert joint[highs, i] == 1


def coupled(n, need, rate):
    """First H in a uniform order for hits, first need for suppression."""
    law = Counter()
    hit_law, slot_law = Counter(), Counter()
    for order in permutations(range(n)):
        slot = frozenset(order[:need])
        for h in range(n + 1):
            hit = frozenset(order[:h])
            p = F(comb(n, h), factorial(n)) * rate**h * (1 - rate)**(n - h)
            law[hit, slot] += p
            slot_law[slot] += p
            hit_law[hit] += p
            assert (slot <= hit) == (h >= need)
    for hit in subsets(range(n)):
        assert hit_law[hit] == rate**len(hit) * (1-rate)**(n-len(hit))
    for slot in subsets(range(n), need):
        assert slot_law[slot] == F(1, comb(n, need))
    assert sum(law.values()) == 1
    return law


def event_test():
    # Given the lift, two low groups and one marked high group.
    # Accepted if either of two different negative witnesses remains.
    rate = F(4, 5)
    dimensions = [(3, 1), (3, 1), (2, 2)]
    laws = [coupled(n, k, rate) for n, k in dimensions]

    def accepts(mask):
        return (0 not in mask[0] and 1 not in mask[1]) or (
            2 not in mask[0] and 0 not in mask[2])

    masked, projected, deficit, loss = [F(0)] * 4
    for (a, pa), (b, pb), (c, pc) in product(*(law.items() for law in laws)):
        hit, slot = zip(a, b, c)
        p = pa * pb * pc
        sparse = any(len(h) < k for h, (_, k) in zip(hit, dimensions))
        masked += p * accepts(hit)
        projected += p * accepts(slot)
        deficit += p * sparse
        loss += p * (accepts(hit) and not accepts(slot))
        if not sparse:
            assert all(s <= h for s, h in zip(slot, hit))
            assert not accepts(hit) or accepts(slot)

    assert projected == F(4, 9)
    assert masked == 2*(1-rate)**2 - (1-rate)**4
    assert masked - projected <= loss <= deficit
    assert deficit == 1 - (1-(1-rate)**3)**2 * rate**2
    # Conditioning on a success first can bias the live position.
    success = sum(p for (h, _), p in laws[0].items() if 0 not in h)
    bias = sum(p for (h, s), p in laws[0].items() if 0 not in h and 0 in s)
    assert bias / success != F(1, 3)
    print("two proofs, masked", masked, "projected", projected,
          "deficit", deficit, "conditional slot frequency", bias / success)


def guard_test(r, d, g):
    # Test the very same arithmetic at both levels, including all zero guesses.
    labels = range(r)
    checks = 0
    for a in range(r + 1):
        for y in subsets(labels):
            if len(y) > a + g:
                continue
            for j in subsets(labels):
                for c in y - j:
                    word = y - j
                    if len(word) < a:
                        continue
                    inc = a + g - len(word)
                    assert 0 <= inc <= g <= d - 1
                    counts = [d + (i in word) + inc * (i == c) for i in labels]
                    assert max(counts) <= 2 * d
                    assert sum(counts) + r - a == r*d + r + g
                    assert {i for i, count in enumerate(counts) if count > d} == word <= y
                    checks += 1
    print("passing guard cases", checks)


if __name__ == "__main__":
    for d in range(1, 6):
        disintegrate(d)
    for n in range(1, 6):
        for k in range(n + 1):
            for rate in [F(0), F(1, 4), F(2, 3), F(1)]:
                coupled(n, k, rate)
    event_test()
    guard_test(6, 3, 2)
