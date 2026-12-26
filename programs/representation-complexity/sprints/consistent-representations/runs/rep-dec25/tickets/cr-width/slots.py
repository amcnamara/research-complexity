"""Small tree tests for visible slot selection. Uses the sibling forest.py."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random

from forest import hull, paths, trees


def neighbor(a, b):
    return a[:-1] == b and a != b or b[:-1] == a and a != b


def branches(st):
    return {x for x in st if x and x[:-1] in st and x+"0" in st and x+"1" in st}


def exits(h, other):
    st = hull(list(h) + other)
    return sum(neighbor(a, b) for a in h for b in st - h)


def min_cut(tree, left, right):
    """Minimum edges realizing a bipartition. Ignore pinned leaves."""
    if isinstance(tree, int):
        return 1000 * (tree in right), 1000 * (tree in left)
    a, b = (min_cut(t, left, right) for t in tree)
    return tuple(min(a[i], a[1-i]+1) + min(b[i], b[1-i]+1) for i in range(2))


def test_selection(tree, hs, selection, leaf):
    if any(hs[a] & hs[b] for a, b in combinations(selection, 2)):
        return "meet"
    out = leaf[len(leaf)-1]
    bad = False
    active = {len(leaf)-1} | {2*a+b for a in selection for b in (0, 1)}
    for a in selection:
        reps = [leaf[2*b] for b in selection if a != b] + [out]
        other = [leaf[b] for b in active if b // 2 != a]
        assert exits(hs[a], reps) == exits(hs[a], other)
        if exits(hs[a], reps) > 2:
            assert hs[a] & branches(hull(reps))
            bad = True
    if bad:
        return "branch"
    for size in range(1, len(selection)+1):
        for segment in combinations(selection, size):
            left = {2*a+b for a in segment for b in (0, 1)}
            assert min(min_cut(tree, left, active - left)) <= 2 * size
    return "good"


def analyze(tree, masks):
    leaf = paths(tree)
    hs = [hull([leaf[i], leaf[i+1]]) for i in range(0, len(leaf)-1, 2)]
    occ = Counter(v for h in hs for v in h)
    # A two-leaf slot has one internal adjacency. A tree edge is named by its child.
    edge = Counter(v for h in hs for v in h if v and v[:-1] in h)
    peak = max(edge.values())
    assert 2 * max(occ.values()) <= 3 * peak
    assert sum(bool(a & b) for a, b in combinations(hs, 2)) <= len(hs)*max(occ.values())
    return Counter(test_selection(tree, hs, m, leaf) for m in masks)


def coalesce(nodes, rng):
    work = list(nodes)
    while len(work) > 1:
        a = work.pop(rng.randrange(len(work)))
        b = work.pop(rng.randrange(len(work)))
        work.append((a, b))
    return work[0]


def mask_bound(k, t=100001):
    g, s = 2*k, k*(t+1)
    slots = 2*g*(4*k+1)*(g*t*t)**2
    meet = Fraction(6*k*g*t*t, slots)
    branch = Fraction(6*k*s*s, slots-t+1)
    assert meet + branch < Fraction(1, 2)
    return meet + branch


def scale_checks():
    for k in (2, 3, 20, 200, 10000, 10**6):
        mask_bound(k)
    # Reduced scale exponents allow actual prefix counts, including partial copies.
    for j in (1, 2, 31, 32, 33, 499, 1001, 10000):
        for r in range(1, 12):
            count = sum((i & -i) == 2**r for i in range(1, j+1))
            assert Fraction(j, 2**(r+1)) - 1 <= count <= Fraction(j, 2**r)
    print("6 exact mask bounds at full group size and 88 prefix counts")


if __name__ == "__main__":
    # A disjoint selection can still have a slot with three exits.
    assert analyze((((0, (2, 3)), (1, (4, 5))), 6), [(0, 1, 2)])["branch"] == 1
    hist = Counter()
    for tree in trees(tuple(range(7))):
        hist.update(analyze(tree, [(0, 1, 2)]))
    assert sum(hist.values()) == 10395 and min(hist[k] for k in ("meet", "branch", "good")) > 0
    print("exhaustive seven leaves", sorted(hist.items()))
    # One probe, two list slots. Condition out unselected bits in the cut check.
    rng = Random(2973)
    hist = Counter()
    masks = [(a, b, c) for a in range(4) for b, c in combinations(range(4, 8), 2)]
    for _ in range(60):
        grouped = [(2*i, 2*i+1) for i in range(8)]
        for nodes in (list(range(16)), grouped, grouped[:3] + list(range(6, 16))):
            hist.update(analyze((coalesce(nodes, rng), 16), masks))
    print("scrambled and grouped masks", sorted(hist.items()))
    scale_checks()
