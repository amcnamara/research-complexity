"""Finite adversarial checks of the disclosure argument in result.md.

A subset of two coordinate axes represents its span over the reals.
This checks the local cases at a disclosed drop, including errors and
abstentions. No assertion about geometric realizability is needed.
"""
from itertools import product
from collections import Counter


def check_cases():
    counts = Counter()
    # Three labels, with two candidate subspaces per label.
    for data in product(range(4), repeat=6):
        blocks = [data[2*j:2*j+2] for j in range(3)]
        for bits in product((0, 1), repeat=3):
            full = 0
            for pair, bit in zip(blocks, bits):
                full |= pair[bit]
            for training in range(8):
                old = span = 0
                held = []
                trials = []
                for j, (pair, bit) in enumerate(zip(blocks, bits)):
                    if training >> j & 1:
                        old |= pair[0] | pair[1]
                        span |= pair[bit]
                    else:
                        held.append(j)
                    if (pair[0] | pair[1]) & ~full:
                        trials.append(j)
                counts["cases"] += 1
                if any(j not in held for j in trials):
                    assert old.bit_count() > span.bit_count()
                    counts["witnessed drop"] += 1
                if old == span:
                    continue
                mistakes = missed = 0
                for j in held:
                    pair, bit = blocks[j], bits[j]
                    expands = [bool(x & ~span) for x in pair]
                    guess = expands.index(False) if expands[0] != expands[1] else None
                    if j in trials:
                        assert expands[1-bit]
                        if guess is None:
                            missed += 1
                            assert expands[bit]
                        else:
                            assert guess == bit
                            counts["correct hit"] += 1
                    if guess is not None and guess != bit:
                        assert expands[bit]
                        mistakes += 1
                    span |= pair[bit]
                assert span == full
                assert mistakes + missed <= 2
                counts["errors"] += mistakes
                counts["missed hits"] += missed
    assert all(counts[key] for key in ("errors", "missed hits", "correct hit"))
    return counts


def mass():
    # For arbitrary predictors depending on past bits, the assigned masses
    # sum to one. Integers are numerators over 4**3.
    for tree in product((0, 1, None), repeat=7):
        total = 0
        for word in product((0, 1), repeat=3):
            node, numerator = 0, 1
            for bit in word:
                guess = tree[node]
                numerator *= 2 if guess is None else 3 if guess == bit else 1
                node = 2*node + 1 + bit
            total += numerator
        assert total == 4**3
    return 3**7


if __name__ == "__main__":
    print(dict(check_cases()))
    print("prediction trees", mass())
