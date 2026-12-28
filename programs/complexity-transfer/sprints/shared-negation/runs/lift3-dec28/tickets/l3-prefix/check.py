"""Finite controls for prefix.md. No hardness assumption tested here."""
from collections import Counter
from itertools import combinations, product
from math import ceil, log2


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def hull(mask):
    """Binary affine hull for a nonempty subset of a two-bit space."""
    pts = bits(mask)
    assert pts and mask < 16
    return 15 if len(pts) >= 3 else mask


def triangles():
    # Three groups incident to (0,1), (1,2), (2,0) in crossing coordinates.
    pair = [[(x >> i & 1) + 2 * (x >> ((i + 1) % 3) & 1)
             for i in range(3)] for x in range(8)]
    spaces = sorted(set(map(hull, range(1, 16))))
    states = {}
    for a in product(spaces, repeat=3):
        sol = sum(1 << x for x, row in enumerate(pair)
                  if all(m >> j & 1 for m, j in zip(a, row)))
        rank = sum(m.bit_count().bit_length() - 1 for m in a)
        states[a] = sol, rank
    inclusions = strict = tight = covers = 0
    for a, (top, r) in states.items():
        if not top:
            continue
        choices = [[m for m in spaces if m & v == m] for v in a]
        supports = {d: set() for d in range(r + 1)}
        for b in product(*choices):
            sub, q = states[b]
            assert sub & top == sub
            if sub:
                inclusions += 1
                lhs = sub.bit_count() << (r - q)
                assert lhs >= top.bit_count()
                if q < r:
                    strict += 1
                    tight += lhs == top.bit_count()
                for d in range(r - q, r + 1):
                    supports[d].add(sub)
        for d, family in supports.items():
            # Exact bad-list count by a union bound with repetitions.
            n = (1 << d) * (1 + ceil(log2(len(family))))
            assert sum((top.bit_count() - z.bit_count()) ** n
                       for z in family) < top.bit_count() ** n
            covers += 1
    print("live inclusions, strict rank drops, tight strict cases, covers:",
          inclusions, strict, tight, covers)


def bins():
    checks = 0
    for k in range(5):
        for count in range(1, 2**k + 1):
            for seq in combinations(range(2**k - 1, -1, -1), count):
                h = min((x-y for x, y in zip(seq, seq[1:])), default=2**k)
                for j in range(k + 1):
                    width = 2 ** (k-j)
                    histogram = Counter(x // width for x in seq)
                    peak = max(histogram.values())
                    assert peak <= 1 + (width - 1) // h
                    assert (j != k and width > h) or peak == 1
                    # Nonconstant score with nonzero values at all prefixes.
                    scores = [sum(1 + ((u >> (j-d)) % 3) for d in range(j+1))
                              for u in range(2**j)]
                    total = sum(histogram[u]*g for u, g in enumerate(scores))
                    assert total <= peak * sum(scores)
                    checks += 1
    steps = 0
    for d in range(64):
        for r in range(d + 1, 128):
            # Minimize the interval, allowing a tie with a larger rank.
            tied = (r-d-1) // 4
            assert r // 4 - tied >= (d+1) // 4
            steps += 1
    print("list-depth pairs, rank roundings:", checks, steps)


if __name__ == "__main__":
    triangles()
    bins()
