"""Exhaustive toy tests for the selector's two variable sets.

Selection uses only outside information. Internal routing is tested on all
partial and inconsistent input rails, including repeated predecessors.
"""
from collections import Counter
from itertools import product

checks = Counter()


def choose(width, admissible):
    prefix = 0
    for k in reversed(range(width)):
        prefix <<= 1
        if not any(v >> k == prefix for v in admissible):
            prefix |= 1
        assert any(v >> k == prefix for v in admissible)
    return prefix


def routed(gates, rails):
    vals = list(rails)
    for op, left, right in gates:
        a = any((left == k) and u for k, u in enumerate(vals))
        b = any((right == k) and u for k, u in enumerate(vals))
        vals.append((op and (a or b)) or (not op and a and b))
    return vals[-1]


def direct(gates, rails):
    vals = list(rails)
    for op, i, j in gates:
        vals.append((vals[i] or vals[j]) if op else (vals[i] and vals[j]))
    return vals[-1]


for width in range(1, 5):
    for mask in range(1, 1 << (2**width)):
        good = [i for i in range(2**width) if mask >> i & 1]
        assert choose(width, good) == min(good)
        checks["prefix"] += 1

for first in product((0, 1), range(4), range(4)):
    for second in product((0, 1), range(5), range(5)):
        pair = first, second
        for word in product((False, True), repeat=4):
            assert routed(pair, word) == direct(pair, word)
            checks["rails"] += 1
            if any(not word[i] and not word[i+2] for i in range(2)):
                checks["unset"] += 1
            if second[1] == second[2] == 4:
                checks["shared"] += 1
print(dict(checks))
