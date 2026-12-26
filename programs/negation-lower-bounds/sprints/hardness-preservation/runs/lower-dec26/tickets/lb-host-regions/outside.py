"""Exhaustive checks on small activated signed formulas and partial exteriors."""
from collections import Counter
from itertools import product
from random import Random


def truth(x, literals):
    return any(x >> i & 1 == bit for i, bit in literals)


def evaluate(table, inside, outside):
    return all(mask >> inside & 1 or truth(outside, clause) for mask, clause in table)


def certificate(table, inside, base, additions, n):
    # The exterior has a fixed base, live choices selected for this
    # example, and zeros at all remaining positions.
    word = base | additions
    active = [c for mask, c in table if not mask >> inside & 1]
    free = (1 << n)-1-base
    queried = 0
    for c in active:
        if truth(word, [(i, b) for i, b in c if not (free >> i & 1)]):
            continue
        used = sum(1 << i for i, _ in c if free >> i & 1)
        queried |= used
        free &= ~used
    assert all(truth(word, c) for c in active)
    return queried


def exercise():
    rng = Random(601)
    n = 5
    inside = range(4)
    counts = Counter()
    for _ in range(56):
        table = []
        for _ in range(6):
            choices = rng.sample(range(n), rng.choice([1, 2, 3]))
            table.append((rng.randrange(1, 15), [(i, rng.randrange(2) if i < 2 else 1)
                                                  for i in choices]))
        negatives = sum(1 << i for i in {i for _, c in table for i, b in c if not b})
        for base, add in product(range(2**n), repeat=2):
            if base & add:
                continue
            for a in inside:
                x = base | add
                if not evaluate(table, a, x):
                    continue
                q = certificate(table, a, base, add, n)
                guess = base | (add & (q | negatives))
                assert evaluate(table, a, guess)
                counts["passes"] += 1
                counts["strict"] += guess != x
                for b in inside:
                    counts["implications"] += 1
                    if not evaluate(table, b, x):
                        assert not evaluate(table, b, guess)
                        if evaluate(table, b, base | (add & q)):
                            counts["missing negative"] += 1
    return counts


def joint_inclusion():
    # On disjoint positions require some image hits for the source
    # before testing a union of the image and an independent mask.
    from math import comb
    from fractions import Fraction as F
    checks = 0
    for m in (6, 7, 8):
        for size in (2, 3):
            for a in (1, 2):
                for j in range(1, m-a+1):
                    # A uniform set of exactly size points is the image surrogate.
                    prob = sum(F(comb(j, h)*comb(m-j-a, size-a-h),
                                 comb(m, size)*4**(j-h))
                               for h in range(min(size-a, j)+1))
                    assert prob <= F(size, m)**a * (F(size, m)+F(1, 4))**j
                    checks += 1
    return checks


if __name__ == "__main__":
    print(dict(exercise()), joint_inclusion())
