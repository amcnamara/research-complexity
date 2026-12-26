"""Exhaust all bank and dispersed pins for a two-owner template.

A core has one compulsory edge and there are two mandatory pairs. j=0
names that edge, j=1 is unused. Address inputs provide a prescribed
word (j,a) or no word. They are never pinned in this finite test.
"""

from itertools import product
from collections import Counter


def run():
    words = [None, *product((0, 1), repeat=2)]
    inputs = list(product(words, (0, 1), (0, 1), (0, 1)))
    cube = list(product(inputs, repeat=2))
    ones = (1 << len(cube)) - 1

    def col(b, predicate):
        return sum(1 << i for i, row in enumerate(cube) if predicate(*row[b]))

    def table(b):
        valid = col(b, lambda word, *_: word is not None)
        dummy = col(b, lambda word, *_: word is not None and word[0] == 1)
        other = col(b, lambda word, *_: word == (0, 1 - b))
        x = col(b, lambda w, x, t, u: x)
        z = col(b, lambda w, x, t, u: t)
        v = col(b, lambda w, x, t, u: u)
        targets = [dummy & x & z & v, valid & x & z & v]
        changed = (dummy | other) & x & z & v
        rows = {}
        for pins in product(range(3), repeat=6):
            # 0, 1 are constants, 2 preserves the shared positive label.
            sx, sw, su, tw, tu, y = [(0, ones, bit)[state]
                                     for state, bit in zip(pins, (x, z, v, z, v, x))]
            ordinary = valid & sx & sw & su & tw & tu & (dummy | y)
            mixed = other & sw & su & (sx | y)
            rows[pins] = ordinary, mixed, (tw, tu)[1 - b]
        return targets, changed, rows

    a, new0, bank0 = table(0)
    b, new1, bank1 = table(1)
    target = {a[i] | b[j]: (i, j) for i, j in product(range(2), repeat=2)}
    assert len(target) == 4
    repair = (2, 2, 2, 1, 1, 0)
    counts = Counter()
    for pins0, (o0, m0, t0) in bank0.items():
        for pins1, (o1, m1, t1) in bank1.items():
            result = o0 | o1 | (m0 & t1) | (m1 & t0)
            if result in target:
                counts[target[result]] += 1
                assert target[result] == (1, 1) and pins0[-1] == pins1[-1] == 2
            if pins0 == pins1 == repair:
                assert result == new0 | new1 and result not in target
    assert counts[(1, 1)] > 0
    print("address and flag rows", len(cube), "physical choices", len(bank0)*len(bank1))
    print("exact identities by pair of single-block masks", dict(counts))


if __name__ == "__main__":
    run()
