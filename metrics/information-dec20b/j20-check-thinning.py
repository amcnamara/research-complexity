"""Finite posterior tests for 329a562a2. Standard library, integer counts."""
from collections import Counter
from fractions import Fraction
from math import log2


def subsets(mask):
    while mask:
        yield mask
        mask = (mask - 1) & mask


def erasure():
    # Accept X=0 surely, each singleton with probability 1/3.
    # For a singleton with chosen hidden D-bit 1 use 2/3, otherwise 0.
    # D is iid fair and marginalized before testing the decoder.
    n = 4
    full = (1 << n) - 1
    accept = [3 if not x else int(x.bit_count() == 1) for x in range(full + 1)]
    messages = (accept, [3 - a for a in accept])
    trials = ties = 0
    total = 3 * (1 << n)
    entropy = {}
    for b in range(full + 1):
        h = 0
        for masses in messages:
            row = Counter()
            for x, w in enumerate(masses):
                row[x & b] += w
            h += sum(w * log2(row.total() / w) for w in row.values() if w)
            for a in [0, *subsets(b)]:
                for seen in [0, *subsets(a)]:
                    fiber = {x: w for x, w in row.items() if w and x & a == seen}
                    if not fiber:
                        continue
                    for guessed in subsets(b ^ a):
                        for answer in [0, *subsets(guessed)]:
                            wrong = Counter()
                            right = Counter()
                            for x, w in fiber.items():
                                bad = ((x ^ answer) & guessed).bit_count()
                                if bad:
                                    wrong[bad] += w
                                    continue
                                k = sum(w <= 3 * row[x ^ bit] and row[x ^ bit] <= 3 * w
                                        for bit in (1, 2, 4, 8) if bit & guessed)
                                right[k] += w
                            assert sum(k * w for k, w in right.items()) <= 3 * wrong[1]
                            for d in range(1, guessed.bit_count() + 1):
                                ok = sum(w for k, w in right.items() if k >= d)
                                assert (d + 3) * ok <= 3 * sum(fiber.values())
                                ties += (d + 3) * ok == 3 * sum(fiber.values())
                                trials += 1
        entropy[b] = h / total
    # At this posterior, erroneously conditioning on the test list
    # {j} iff X=0 turns probability 3/7 into one.
    assert Fraction(accept[0], sum(accept)) == Fraction(3, 7)
    assert ties
    # Multilinear derivative by exact Bernstein weights at t=4/5.
    derivative = 0
    for i in (1, 2, 4, 8):
        for b in [0, *subsets(full ^ i)]:
            derivative += Fraction(4**b.bit_count(), 5**(n-1)) * (
                1 - entropy[b | i] + entropy[b])
    assert 0 < derivative <= 5 * (n - entropy[full]) + 1e-13
    return trials, ties, derivative, n - entropy[full]


def lists():
    # Test every nonempty flat posterior on F2^4 against all 15 nonzero rows.
    words = range(16)
    columns = [sum(1 << d for d in words if (d & r).bit_count() & 1)
               for r in range(1, 16)]
    high, threshold_ties = 0, 0
    for support in range(1, 65536):
        size = support.bit_count()
        selected = []
        for r, col in enumerate(columns, 1):
            votes = (col & support).bit_count()
            best = max(votes, size - votes)
            threshold_ties += 4 * best == 3 * size
            if 4 * best > 3 * size:
                selected.append(r)
        if len(selected) < 4:
            continue
        # Each selected bit costs 1-h(1/4) = (3/4)log2(3)-1.
        # Four distinct nonzero rows have rank >= 3.
        span = {0}
        for r in selected[:4]:
            span |= {x ^ r for x in span}
        assert len(span) >= 8
        assert (16 * 8)**4 >= size**4 * 3**9
        high += 1
    return high, threshold_ties


if __name__ == "__main__":
    print("Decoder tests, ties, derivative and information:", erasure())
    print("Long lists and individual boundary ties:", lists())
