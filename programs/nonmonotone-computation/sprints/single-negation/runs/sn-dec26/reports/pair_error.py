"""Check the directed tables and both guard values in the four-tag test."""
from collections import Counter
from itertools import combinations, permutations

vertices = range(4)
edges = list(combinations(vertices, 2))
arcs = list(permutations(vertices, 2))
counts = Counter()
for mask in range(1 << 12):
    bits = {e: (mask >> i) & 1 for i, e in enumerate(arcs)}
    a = sum(1 for k in vertices for i, j in edges
            if k not in (i, j) and not (bits[k, i] or bits[k, j]))
    b = sum(bits[i, j] and bits[j, i] for i, j in edges)
    assert 8 - a <= sum(bits.values()) <= 6 + b
    counts[a, b] += 1
assert sum(counts.values()) == 4096
assert [counts[2 - j, j] for j in range(3)] == [24, 60, 30]

base = {(0, 1), (1, 2), (2, 3), (3, 0), (0, 2), (1, 3)}
patterns = [base, base, base | {(2, 0), (3, 1)}]
fail = Counter()
for pattern in patterns:
    for p in permutations(vertices):
        graph = {(p[i], p[j]) for i, j in pattern}
        for r in (1, 2):
            for tags in combinations(vertices, r):
                t = set(tags)
                outputs = {i for i in vertices if len(t - {i}) >= 2
                           or any((j, i) in graph for j in t)}
                for pair in edges:
                    e = set(pair)
                    new = (t - e) | (e - outputs)
                    for g in (0, 1):
                        new_guard = len(new) >= 3 or (g and len(new) >= 1)
                        fail[tags, pair, g] += int(new_guard != g)
assert len(fail) == 120 and Counter(fail.values()) == {0: 102, 8: 18}
assert all(errors == 8 * (set(tags).isdisjoint(pair) if len(tags) == 1 and not g
                         else (tags == pair and g))
           for (tags, pair, g), errors in fail.items())
print("tables", sum(counts.values()), "draws", len(patterns) * 24,
      "failures by pinned request", dict(Counter(fail.values())))
