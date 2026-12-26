"""Expand the deletion words, test the resulting partition, and price it.

Run with Python 3.11 or later and assertions enabled. No external packages.
Vertices are rows 0,...,a-1 followed by columns a,...,a+b-1.
"""
from collections import Counter
from itertools import combinations, product
from math import comb


def expand(a, b):
    """Return an explicit fixed list of (positive mask, negative mask, output)."""
    assert a >= 1 and b >= 1
    terms = []
    first_stage = Counter()
    suffixes = Counter()

    def add(pos, neg, w, v):
        i, j = sorted((w, v))
        assert i < a <= j
        cell = 1 << (i*b + j-a)
        assert not (pos | neg) & cell
        return (pos | cell, neg) if w == i else (pos, neg | cell)

    def descend(i, j, pos, neg, losses):
        if i < a and j < a+b:
            descend(i+1, j, *add(pos, neg, j, i), losses+[(i, j)])
            descend(i, j+1, *add(pos, neg, i, j), losses+[(j, i)])
            return
        row = i < a
        root, size = (i, b) if row else (j, a)
        # A reversed loss list always visits parents before children.
        seen = {root}
        k = 0
        for v, w in reversed(losses):
            assert v not in seen and w in seen
            seen.add(v)
            if w == root:
                k += 1
            elif (v < a) != row:
                terms.append((*add(pos, neg, v, root), "rectangle"))
                pos, neg = add(pos, neg, root, v)
        assert (pos | neg).bit_count() == len(losses) + size - k
        first_stage[row] += 1
        suffixes[row] += k
        terms.append((pos, neg, root))

    descend(0, a, 0, 0, [])
    c = comb(a+b, a)
    assert first_stage == Counter({True: comb(a+b-1, a-1), False: comb(a+b-1, b-1)})
    assert suffixes == Counter({True: c-1, False: c-1})
    expected = (b+1)*first_stage[True] + (a+1)*first_stage[False] - 2*(c-1)
    assert len(terms) == expected
    if a == b:
        assert expected == (a-1)*c + 2
    return terms


def check(a, b, exhaustive):
    terms = expand(a, b)
    d = a*b if min(a, b) == 1 else a+b+max(a, b)-2
    degrees = Counter((p | q).bit_count() for p, q, label in terms)
    assert max(degrees) == d
    assert len({(p, q) for p, q, label in terms}) == len(terms)
    assert sum(m << (d-k) for k, m in degrees.items()) == 1 << d
    stars = [((1 << b)-1) << (i*b) for i in range(a)]
    stars.extend(sum(1 << (i*b+j) for i in range(a)) for j in range(b))
    complete = (1 << (a*b))-1
    # Check for any pair of rows with witnessed differences in both directions.
    def alternating(pos, neg):
        rows = [(pos >> (i*b) & ((1 << b)-1), neg >> (i*b) & ((1 << b)-1))
                for i in range(a)]
        return any((p & s) and (q & r) for (p, q), (r, s) in combinations(rows, 2))

    truth = [None]*(1 << (a*b)) if exhaustive else None
    for p, q, label in terms:
        assert not p & q and (p | q) <= complete
        if label == "rectangle":
            assert alternating(p, q)
        else:
            assert (p if label < a else q) & stars[label] == stars[label]
        if exhaustive:
            free = complete ^ (p | q)
            mask = free
            while True:
                assert truth[p | mask] is None
                truth[p | mask] = label
                if mask == 0:
                    break
                mask = (mask-1) & free

    if not exhaustive:
        return len(terms)
    assert None not in truth
    ordered = sacrifices = 0
    for x, label in enumerate(truth):
        z = complete ^ x
        winners = [i for i, star in enumerate(stars)
                   if (x if i < a else z) & star == star]
        if not alternating(x, z):
            assert label == winners[0]
            ordered += 1
        if label == "rectangle" and winners:
            sacrifices += 1
    if a == b:
        print(f"side {a}, cubes {len(terms)}, degree {d}, ordered {ordered}, "
              f"rectangle chosen with a source {sacrifices}")
    return truth


if __name__ == "__main__":
    tests = 0
    for a, b in product(range(1, 9), repeat=2):
        if max(a, b) <= 4 or a*b <= 16:
            check(a, b, True)
            tests += 1
    print(f"full truth tables {tests}")
    for a, b in [(1, 101), (2, 28), (3, 17), (5, 10), (10, 5), (6, 6), (8, 8)]:
        print(f"{a} by {b}: {check(a, b, False)} legal distinct terms, volume 1")
