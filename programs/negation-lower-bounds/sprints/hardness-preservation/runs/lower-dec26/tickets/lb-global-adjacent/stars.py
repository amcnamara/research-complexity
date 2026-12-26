"""Finite checks for the star counts and the residual fractional placement."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb

edges = tuple(combinations(range(6), 2))
offsets = (47948, -23425, 36440, -23110, -37853,
           6683, 28742, 21305, -104678, -42561,
           -33240, 92543, -18782, -3839, 53827)
length = {e: 1_000_000 + offset for e, offset in zip(edges, offsets, strict=True)}
stars = {v: tuple(e for e in edges if v in e) for v in range(6)}
L = 5_000_000
assert len(set(length.values())) == 15
lo, hi = min(length.values()), max(length.values())
assert 2*lo > hi and 4*hi < L < 6*lo and sum(length.values()) == 3*L

tight = []
tested = 0
for pattern in combinations_with_replacement(edges, 5):
    tested += 1
    if sum(length[e] for e in pattern) == L:
        tight.append(pattern)
assert set(tight) == set(stars.values()) and len(tight) == 6
assert tested == comb(19, 5)
print(tested, "multisets,", len(tight), "exact stars")

# All possible multisets of touched star centres for these parameters.
# Equal-size reservations subtract the same number on both sides.
states = roles = 0
for m in range(1, 23):
    for size in range(m//4 + 1):
        for touched in combinations_with_replacement(range(6), size):
            states += 1
            s = [touched.count(i) for i in range(6)]
            bins = 3*m-size
            available = {e: m-s[i]-s[j] for e in edges for i, j in [e]}
            assert sum(length[e]*available[e] for e in edges) == bins*L
            probability = [Fraction(m-2*t, 2*bins) for t in s]
            assert min(probability) > 0 and sum(probability) == 1
            if m % 2 == 0:
                assert all(m//2-s[i] + m//2-s[j] == available[i, j]
                           for i, j in edges)
            for e in edges:
                # Use of each individual free source of type e, summed
                # over the remaining bins and both roles that require e.
                roles += 1
                mass = sum(p for i, p in enumerate(probability) if e in stars[i])
                assert available[e] > 0 and bins*mass/available[e] == 1
print(states, "reservations,", roles, "unit margins")

# Each join of two nontrivial segments changes degree at 2r endpoints
# and contributes r new edges. Compare polynomial expressions directly.
counts = 0
for r in range(1, 8):
    for m in range(1, 23):
        M = 2**m
        n = r*(4*M+3*m)*L
        lower = 15*(M+m)+M
        upper = 15*M+M+3*m

        def edge_count(j):
            return j*comb(r, 2) + (j-1)*r

        a = (M+m)*sum(map(edge_count, length.values())) + M*edge_count(L)
        b = M*sum(map(edge_count, length.values())) + (M+3*m)*edge_count(L)
        assert b-a == 12*r*m and 2*r*(lower-upper) == 2*(b-a)
        assert 2*a == n*(r+1)-2*r*lower and 2*b == n*(r+1)-2*r*upper
        counts += 1
print(counts, "degree and edge counts")
