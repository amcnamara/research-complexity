"""Positive parity flags on the length-15 simplex code.
The dense check graph and a sparser diagnostic share the same encoder.
"""
from collections import Counter
from itertools import combinations


V = range(1, 16)
checks = {(a, b, a ^ b) for a, b in combinations(V, 2) if a ^ b > b}
remove = {(5, 10, 15), (1, 2, 3), (6, 11, 13), (7, 9, 14), (4, 8, 12),
          (3, 13, 14), (6, 9, 15), (7, 11, 12), (1, 4, 5), (2, 8, 10)}
assert len(checks) == 35 and remove <= checks


def estimates(lines, degree):
    pairs = {i: [tuple(v for v in check if v != i) for check in lines if i in check] for i in V}
    assert all(len(v) == degree for v in pairs.values())
    return pairs


def parity(a, b):
    zero = 1 if a & b else 0
    one = 2 if (a & 1 and b & 2) or (a & 2 and b & 1) else 0
    return zero | one


def step(flags, pairs):
    out = {}
    for i, sources in pairs.items():
        values = [parity(flags[x], flags[y]) for x, y in sources]
        out[i] = sum(f for f in (1, 2) if 2*sum(bool(v & f) for v in values) > len(values))
    return out


def perturb(word, errors, replacement):
    return {i: replacement if i in errors else word[i] for i in V}


full = estimates(checks, 7)
sparse = estimates(checks-remove, 5)
count = 0
for m in range(16):
    word = {i: 1 << ((m & i).bit_count() % 2) for i in V}
    for bad in combinations(V, 3):
        # Minimum honest-exact case and maximum honest-subrecord case.
        for replacement in (0, 3):
            assert step(perturb(word, bad, replacement), full) == word
            count += 1

hist = Counter()
for bad in combinations(V, 3):
    word = {i: 1 for i in V}
    flags = perturb(word, bad, 3)
    for r in range(1, 7):
        flags = step(flags, sparse)
        if flags == word:
            hist[r] += 1
            break
    else:
        hist["still wrong"] += 1
assert count == 14560
assert hist == {1: 25, 2: 228, 3: 24, "still wrong": 178}
print("extreme tests", count, "reduced checks", dict(hist))
