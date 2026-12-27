"""Small positive banks for (10)-(12). Verify predictions on known inputs."""

from functools import reduce
from itertools import product
from operator import or_

from extraction import subwords


def evaluate(terms, x):
    return sum(1 << i for i, groups in enumerate(terms)
               if any(not g & ~x for g in groups))


def joined(values):
    return reduce(or_, values, 0)


def bank_checks():
    total = marked = empty = first_miss = ors = 0
    universe = 7
    # A positive test is the OR of any two raw conjunctions, repetitions allowed.
    choices = [(a, b) for a in range(8) for b in range(a, 8)
               if a == b or (a & ~b and b & ~a)]
    for bank in product(choices, repeat=3):
        supports = [a | b for a, b in bank]
        for x in range(8):
            pattern = evaluate(bank, x)
            selected = [i for i in range(3) if pattern >> i & 1]
            words = [joined(row) for row in product(*(bank[i] for i in selected))]
            assert any(not w & ~x and evaluate(bank, w) == pattern for w in words)
            first_miss += evaluate(bank, words[0]) != pattern
            # Only the overlap of the two unions must be copied from x.
            yes = joined(supports[i] for i in selected)
            no = joined(g for i, g in enumerate(supports) if i not in selected)
            cut = yes & no
            private = yes & ~no
            candidates = [private | a for a in subwords(cut)]
            chosen = private | (cut & x)
            assert chosen in candidates and evaluate(bank, chosen) == pattern
            marked += len(candidates)
            empty += cut == 0
            total += 1
    for bank in product(range(8), repeat=3):
        def encode(x):
            return sum(1 << i for i, g in enumerate(bank) if g & x)
        for x in range(8):
            pattern = encode(x)
            chosen = universe ^ joined(g for i, g in enumerate(bank) if not pattern >> i & 1)
            assert not x & ~chosen and encode(chosen) == pattern
            ors += 1
    print("two-term words", total, "errors choosing first", first_miss,
          "cut assignments", marked, "empty cuts", empty, "OR words", ors)


def separation():
    # Noncontainment makes the raw answer constant on each pattern, and
    # checking containment is safe against every subset of a negative pattern.
    count = controls = 0
    for inputs in product(range(4), repeat=4):
        if any(not (inputs[i] & ~inputs[j])
               for i in (1, 3) for j in (0, 2)):
            continue
        for y in (0, 2):
            for b in subwords(inputs[y]):
                assert not any(not inputs[z] & ~b and z & 1 for z in range(4))
                controls += 1
        count += 1
    print("noncontainment families", count, "subset checks", controls)


if __name__ == "__main__":
    bank_checks()
    separation()
