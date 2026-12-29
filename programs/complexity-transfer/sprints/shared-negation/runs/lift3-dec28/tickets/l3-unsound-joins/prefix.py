"""Prefix groups, with three independent optional pairs on a two-site chain."""
from collections import Counter
from itertools import product
from math import e, log2


def entropy(counts):
    n = sum(counts.values())
    return sum(v / n * log2(n / v) for v in counts.values())


def mismatch(choices, prefix):
    return any(group >> (1-b) & 1 for group, b in zip(choices, prefix))


def run():
    p = 3
    for r in range(p+1):
        labels = list(product((0, 1), repeat=r))
        for raw in product(range(4), repeat=p):
            double = 3 in raw
            for value in (False, True):
                w = value or double
                assert all(mismatch(raw, y) or w for y in labels) == w
        hist = [Counter() for _ in labels]
        rejected = Counter()
        for digits in product(range(8), repeat=2):
            def z(d):
                return (d & 1) ^ ((d >> 1) & (d >> 2) & 1)
            positive = all(z(d) for d in digits)
            for aux in product((1, 2), repeat=p):
                # On complete masks F is W. Left inputs include one ordinary site.
                misses = 0
                for i, y in enumerate(labels):
                    guard = mismatch(aux, y)
                    if positive:
                        record = None if guard else (digits[0], aux)
                        hist[i][record] += 1
                    elif not guard:
                        misses += 1
                        rejected[i] += 1
                assert misses == int(not positive)
        assert len(set(rejected.values())) == 1 and len(rejected) == len(labels)
        ent = max(entropy(h) for h in hist)
        assert ent <= (6 + p + log2(e)) / len(labels)
        print("prefix bits", r, "rejected per check", rejected[0],
              "max conditional entropy", round(ent, 6))


if __name__ == "__main__":
    run()
