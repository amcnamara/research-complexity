"""Finite tests of the challenge tree, batch separation and (39)."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, prod

counts = Counter()


def tree(n, m, b, colors):
    labels = set(range(n))
    weights = {}
    for k in range(m+1):
        for seq in combinations(labels, k):
            prefix = frozenset(seq)
            # Several fractional charges, chosen before colors are assigned.
            weights[prefix] = tuple(Fraction((i+sum(seq)+1) % 5, 4)
                                    if i not in prefix else Fraction(0)
                                    for i in range(n))

    def walks(part, seen):
        if len(seen) > m:
            return Fraction(1)
        return sum((2*weights[seen][i]*walks(part, seen | {i}) for i in part-seen),
                   Fraction(0))

    all_paths = walks(labels, frozenset())
    cap = max(sum(w) for w in weights.values())
    assert all_paths <= (2*cap)**(m+1)
    tally = Fraction(0)
    for word in product(range(b), repeat=n):
        part = {i for i in labels if word[i] < colors}
        mass = walks(part, frozenset())
        tally += mass
        if all(prod(1-w[i] for i in part) < Fraction(1, 2) for w in weights.values()):
            assert mass >= 1
            counts["bad"] += 1
        counts["trees"] += 1
    assert tally == all_paths * b**(n-m-1) * colors**(m+1)


for size in (4, 5, 6):
    for depth in (1, 2):
        tree(size, depth, 3, 2)

for g in range(1, 5):
    batches = set(range(4*g))
    for obstruction in combinations(batches, 2*g):
        assert len(batches-set(obstruction)) == 2*g
        counts["batches"] += 1


def boundary(g, u):
    base = set(range(u))
    keys = list(map(frozenset, combinations(range(u), g-1)))
    l = (1+isqrt(1+8*len(keys)))//2
    outside = list(range(u, u+l))
    pairs = list(combinations(outside, 2))
    while len(pairs) < len(keys):
        pairs.append((u+2*len(pairs)+l, u+2*len(pairs)+l+1))
    edges = [base-key | {p} for key, pair in zip(keys, pairs) for p in pair]
    for t in combinations(base, g):
        edges.append((base-set(t)) | {p[0] for s, p in zip(keys, pairs) if s.issubset(t)})
    universe = set().union(*edges)
    for seq in combinations(universe, g):
        assert any(e.isdisjoint(seq) for e in edges)
        counts["avoidable"] += 1
    for s, pair in zip(keys, pairs):
        assert all(e.intersection(s | set(pair)) for e in edges)
        counts["hits"] += 1
    assert comb(l, 2) <= len(keys) < comb(l+1, 2)
    for coloring in product(range(l-1), repeat=l):
        assert any(coloring[i] == coloring[j] for i, j in combinations(range(l), 2))
        counts["collisions"] += 1


boundary(2, 8)
boundary(3, 6)
assert counts["bad"] > 0
print(dict(counts))
