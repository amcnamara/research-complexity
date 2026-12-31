"""Check the two-variable collision test for the unit-clause review."""

from collections import Counter
from itertools import combinations_with_replacement, product


def check():
    words = list(product("01", repeat=2))
    entries = [p for p in product("01*", repeat=2) if p.count("*") <= 1]
    coverage = Counter()
    for pair in combinations_with_replacement(entries, 2):
        records = {}
        for j, p in enumerate(pair):
            for word in words:
                if any(a != "*" and a != b for a, b in zip(p, word)):
                    continue
                bits = tuple(b for a, b in zip(p, word) if a == "*")
                assert (j, bits) not in records
                records[j, bits] = word
                suffix = iter(bits)
                assert tuple(next(suffix) if a == "*" else a for a in pair[j]) == word
        left, right = pair
        if "*" in left and "*" in right:
            kind = "crossing" if left.index("*") != right.index("*") else "parallel"
            if left == right:
                kind = "duplicate"
            coverage[kind, len(set(records.values()))] += 1
    assert coverage == {("duplicate", 2): 4, ("crossing", 3): 4, ("parallel", 4): 2}
    print(coverage)


if __name__ == "__main__":
    check()
