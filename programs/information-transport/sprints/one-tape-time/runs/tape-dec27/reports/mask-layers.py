"""Finite checks for the dyadic request mask. No machine or decoder."""

subsets = minors = 0
for n in range(1, 17):
    p = (n - 1).bit_length()
    levels = [[(i, i + (1 << j)) for i in range(n)
               if not (i >> j & 1) and i + (1 << j) < n] for j in range(p)]
    assert 2 * sum(map(len, levels)) >= n * (p - 2)
    for mask in range(1 << n):
        size = mask.bit_count()
        internal = sum((mask >> i) & (mask >> k) & 1
                       for layer in levels for i, k in layer)
        if size:
            assert (1 << (2 * internal)) <= size ** size
        subsets += 1
    for layer in levels:
        for mask in range(1, 1 << len(layer)):
            cut = [edge for j, edge in enumerate(layer) if (mask >> j) & 1]
            for r, (_, target) in enumerate(cut):
                for c, (source, _) in enumerate(cut[:r + 1]):
                    d = target - source
                    assert (d > 0 and (d & (d - 1)) == 0) == (r == c)
            minors += 1
print(subsets, "subsets and", minors, "dyadic minors through length sixteen")

# The number of x,z choices in a single rectangle is at most 2^r.
# For a nonempty x set test the largest z fibre satisfying all
# four-point identities. Fixing its weight can only shrink this fibre.
from math import comb

rectangles = layers = 0
for r in range(1, 5):
    points = range(1 << r)
    for select in range(1, 1 << (1 << r)):
        xs = [x for x in points if (select >> x) & 1]
        allowed = [z for z in points
                   if all(((xs[0] ^ x) & z).bit_count() % 2 == 0 for x in xs)]
        assert len(xs) * len(allowed) <= 1 << r
        rectangles += 1
for n in range(1, 65):
    for r in range(1, n + 1):
        for k in range(n + 1):
            # Sum the largest full-mask atom at each fixed complement.
            s = min(k, n - k)
            feasible = range(max(0, k - r), min(n - r, k) + 1)
            numer = sum(comb(n - r, j) for j in feasible)
            assert numer * n**r <= comb(n, k) * (n + 1) * (n - s)**r
            layers += 1
print(rectangles, "nonempty projections and", layers, "layer bounds")
