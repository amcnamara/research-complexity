"""Small exact falsification test for the deletion rank calculation.

These are abstract binary masks and boundary orientations only.
No realizability or size estimate for graphs is inferred.
"""
from collections import Counter
from itertools import combinations, product


def rank(vecs):
    span = {0}
    for v in vecs:
        span |= {x ^ v for x in span}
    return len(span).bit_length()-1


def subsets(items):
    for i in range(len(items)+1):
        yield from combinations(items, i)


def orientations(n):
    pairs = list(combinations(range(n), 2))
    totals = Counter()
    for words in product((0, 1), repeat=len(pairs)):
        slots = [set() for _ in range(n)]
        for (x, y), bit in zip(pairs, words, strict=True):
            slots[x].add(bit)
            slots[y].add(bit ^ 1)
        totals[sum(map(len, slots))] += 1
    assert min(totals) == 2*n-2
    assert sum(totals.values()) == 2**len(pairs)
    print("boundary orientations", n, sorted(totals.items()))


def masks(width):
    # Four physical columns. Only the first width occur on any test.
    # Allow every possible choice of test subset for this one winner.
    histogram = Counter()
    for columns in product(range(4), repeat=4):
        if rank(columns[:width]) != 2:
            continue
        image = [0]
        for c in columns:
            image.extend([a ^ c for a in image])
        tests = [i for i in range(1 << width) if image[i]]
        quiet = [i for i in range(1, 16) if not image[i]]
        for t in subsets(tests):
            if not t:
                continue
            visible = rank(image[i] for i in t)
            for q in subsets(quiet):
                full = rank(t+q)
                hidden = rank(i >> width for i in q)
                loss = full-hidden-visible
                assert 0 <= loss <= width-2
                histogram[loss] += 1
    assert set(histogram) == set(range(width-1))
    print("test columns", width, "dimension excess and cases", sorted(histogram.items()))


if __name__ == "__main__":
    orientations(4)
    orientations(6)
    masks(2)
    masks(3)
