"""Verify all local tables for the six-omission comparison using the kernel formula."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb
from fractions import Fraction as F

from omit import coefficient


def check(witness, middle, scale):
    # The plane has basis x=1, e=2. Coset representatives are independent
    # modulo that plane, so one selected point per coset can be fixed.
    table = {}
    for differences in combinations_with_replacement(range(-1, 4), 3):
        outer = tuple(x for base, d in zip((4, 8, 16), differences, strict=True)
                      for x in ((base,) if d < 0 else (base, base ^ d)))
        actual = coefficient(witness, middle+outer, 6, 1)
        singles = differences.count(-1)
        mixed = sum(d in (1, 3) for d in differences)
        assert actual * (1 << singles) >= scale * (2-mixed), (differences, actual)
        table[differences] = actual
    small = Counter()
    # Check all the grouped sums directly for three copies of the four
    # coset points with arbitrary binary multiplicities zero or one.
    options = []
    for counts in product(range(2), repeat=4):
        if sum(counts) == 0:
            continue
        choices = Counter({-1: sum(counts), 0: sum(comb(c, 2) for c in counts)})
        for i in range(4):
            for j in range(i):
                choices[i ^ j] += counts[i]*counts[j]
        assert sum(choices.values()) == comb(sum(counts)+1, 2)
        assert F(choices[1]+choices[3], sum(counts)**2) <= F(1, 4)
        options.append([(d, m) for d, m in choices.items() if m])
    for triple in product(options, repeat=3):
        value = sum(table[tuple(sorted((i, j, k)))] * a*b*c
                    for (i, a), (j, b), (k, c) in product(*triple))
        assert value > 0
        small[value] += 1
    print('word', witness, 'inside plane', middle, 'scale', scale, 'entries', len(table),
          'negative', sum(x < 0 for x in table.values()), 'small sums', small.total(),
          'minimum', min(small))


if __name__ == '__main__':
    check((1, 1), (2, 2, 2), 24)
    check((1, 1), (2, 2, 3), 8)
    check((1, 2, 3), (2, 2), 8)
