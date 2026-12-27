"""Reverse masses on tiny product spaces and all directed graphs of order four."""
from collections import Counter
from itertools import combinations, product
from math import comb


def sub(w):
    v = w
    while True:
        yield v
        if not v:
            return
        v = (v - 1) & w


def mass(w, length, inv):
    # Common denominator inv ** length, for Bernoulli bias 1/inv.
    return (inv - 1) ** (length - w.bit_count())


def records(m, u, k, d, cap):
    full, inside = (1 << m)-1, (1 << u)-1
    plants = [s for s in sub(full) if s.bit_count() == k]
    hidden = [t for t in sub(inside) if t.bit_count() == d]
    w = Counter()
    old = 0
    for s in plants:
        for t in hidden:
            if t & ~s:
                continue
            for add in sub(s ^ t):
                if add.bit_count() > cap:
                    continue
                for b in sub(full ^ (t | add)):
                    for mask in sub(inside & ~(t | add)):
                        enlarged, plus = mask | t, b | add
                        assert enlarged ^ t == mask and plus ^ add == b
                        w[plus, enlarged, t] += mass(b, m, 5) * mass(mask, u, 3)
                        old += 1
    price = sum(comb(k, j)*4**j for j in range(cap+1))
    # Each record may choose its own favorite hidden set. The sum of
    # max masses also bounds every deterministic selection from the record.
    best = {}
    for (plus, enlarged, t), n in w.items():
        assert n <= (mass(plus, m, 5) * mass(enlarged, u, 3) *
                     3**d * comb(m-d, k-d) * price)
        key = plus, enlarged
        best[key] = max(best.get(key, 0), n)
    assert sum(best.values()) <= 5**m * 3**u * 3**d * comb(m-d, k-d) * price
    return old, len(w), len(best)


def check_cuts():
    # Tiny cut lemma. With four unit vertices, require an incoming
    # edge for every set of size 1 or 2. A source component must have
    # at least 3 vertices. Test also the version allowing one edge deletion.
    vertices = set(range(4))
    pairs = [(i, j) for i in vertices for j in vertices if i != j]
    cuts = [set(c) for size in (1, 2) for c in combinations(vertices, size)]
    counts = Counter()
    for mask in product((False, True), repeat=len(pairs)):
        edges = {(i, j) for on, (i, j) in zip(mask, pairs) if on}
        lower = min(sum(i not in s and j in s for i, j in edges) for s in cuts)
        if not lower:
            continue
        for lost in [None] + (list(edges) if lower >= 2 else []):
            reach = edges - {lost} | {(i, i) for i in vertices}
            for h in vertices:
                reach |= {(i, j) for i in vertices for j in vertices
                          if (i, h) in reach and (h, j) in reach}
            assert max(sum((i, j) in reach and (j, i) in reach for j in vertices)
                       for i in vertices) >= 3
            counts[lost is not None] += 1
    return counts[False], counts[True]


if __name__ == "__main__":
    for setting in [(5, 3, 2, 1, 1), (7, 5, 3, 2, 1), (7, 3, 4, 1, 2)]:
        print(setting, records(*setting))
    print("directed graphs and deletions", check_cuts())
