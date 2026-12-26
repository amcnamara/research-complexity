"""Enumerate small degree vectors and compute the order by two methods."""
from collections import defaultdict
from itertools import combinations


def graphs(w):
    edges = list(combinations(range(w), 2))
    degree = []
    for m in range(1 << len(edges)):
        d = [0]*w
        for l, (i, j) in enumerate(edges):
            if m >> l & 1:
                d[i] += 1
                d[j] += 1
        degree.append(tuple(d))
    return degree


def reaches(values, key):
    # Quotient by equal values. Use all one-edge steps from all realizations.
    classes = sorted(set(values), key=key)
    index = {x: i for i, x in enumerate(classes)}
    keys = [index[x] for x in values]
    incoming = [set() for _ in classes]
    for g, i in enumerate(keys):
        bits = g
        while bits:
            e = bits & -bits
            j = keys[g-e]
            if i != j:
                assert j < i
                incoming[i].add(j)
            bits -= e
    lower = []
    for i, pred in enumerate(incoming):
        mask = 1 << i
        for j in pred:
            mask |= lower[j]
        lower.append(mask)
    return classes, lower


def exact(w, degree):
    vectors, lower = reaches(degree, sum)
    hist = defaultdict(int)
    for i, v in enumerate(vectors):
        m = sum(v)//2
        for j, t in enumerate(v):
            hist[j, 0, t] |= 1 << i
            hist[j, 1, m-t] |= 1 << i
    for j in range(w):
        for sign in (0, 1):
            for t in range(1, w*w+1):
                hist[j, sign, t] |= hist[j, sign, t-1]
    comparable = missing = 0
    for i, v in enumerate(vectors):
        m = sum(v)//2
        raw = balanced = (1 << len(vectors))-1
        for j, t in enumerate(v):
            raw &= hist[j, 0, t]
            balanced &= hist[j, 1, m-t]
        assert lower[i] == raw & balanced
        comparable += lower[i].bit_count()
        missing += (raw & ~balanced).bit_count()
    if w == 6:
        a, b = vectors.index((1,)*6), vectors.index((3, 3, 1, 1, 1, 1))
        # Two increments on the same pair require a change of realization.
        assert lower[b] >> a & 1
    print("w", w, "vectors", len(vectors), "comparable", comparable,
          "false degree-only comparisons", missing)


def adjacent(w, degree):
    comparisons = 0
    # Up to permutations, choose the number of vertices of threshold r.
    for r in range(w):
        for n in range(w+1):
            sets = [sum(1 << i for i, x in enumerate(d) if x >= r+(i >= n))
                    for d in degree]
            high, lower = reaches(sets, int.bit_count)
            for i, B in enumerate(high):
                expected = sum(1 << j for j, A in enumerate(high) if A & B == A)
                assert expected == lower[i]
                comparisons += expected.bit_count()
    print("adjacent cutoffs", w, comparisons)


if __name__ == "__main__":
    for w in range(2, 7):
        degree = graphs(w)
        exact(w, degree)
        adjacent(w, degree)
