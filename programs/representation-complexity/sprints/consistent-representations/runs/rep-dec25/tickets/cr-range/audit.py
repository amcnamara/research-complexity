"""Exact finite checks for trees.md. Run python3 -B audit.py."""

from itertools import product
from math import comb, prod
from random import Random


def matching_counts(m, h):
    """Match m labeled points, h inside. Count by number of inside pairs."""
    assert m % 2 == 0 and 0 < h <= m // 2
    # No inside pairs. Assign h outside partners, then pair the leftovers.
    term = prod(range(m - 2*h + 1, m - h + 1)) * prod(range(1, m - 2*h, 2))
    counts = [term]
    for r in range(h // 2):
        term, rem = divmod(term * (h-2*r) * (h-2*r-1),
                           2 * (r+1) * (m-2*h+2*r+2))
        assert rem == 0
        counts.append(term)
    total = prod(range(1, m, 2))
    assert sum(counts) == total
    assert (m-1) * sum(i*c for i, c in enumerate(counts)) == comb(h, 2) * total
    return counts


def bounds(t):
    s = 128 * t
    k, b = 8*s*s, 24*s+1
    h = (b+2) // 3
    counts = matching_counts(b-1, h)
    assert 16 * sum(counts[4*t:]) >= sum(counts)
    assert 96 * (b-h) * sum(counts[4*t:]) >= 2 * b * sum(counts)
    assert (k-96*t*t) // (12*t) >= 10000*t
    # Recompute the expectation in (8) using binomial multiplicities.
    q = 6*t
    numerator = sum(comb(q, a) * 2**(q-a) for a in range(q+1))
    assert numerator == 3**q and 2**(2*t) * numerator < 4**q
    assert 2**(7*t+1) * 191**(10000*t) < 192**(10000*t)
    assert 2**(2*t-4) > 2**t and 2**b > k+t+2


def fixed_futures(points, stages, rows, m, coupled=False):
    """Each digit encodes (row, sign). Compare column sets as bit masks."""
    mask = (1 << rows) - 1
    failures = 0
    for i in range(stages):
        table = {}
        for point in points:
            row, sign = divmod(point[i], 2)
            columns = table.setdefault(point[:i], ({}, {}))[sign]
            y = point[i+1:]
            columns[y] = columns.get(y, 0) | (1 << row)
        largest = max(((a & b & mask).bit_count()
                       for left, right in table.values()
                       for u, a in left.items() for v, b in right.items()
                       if not coupled or u == v), default=0)
        failures += 4*m*m*largest < rows
    return failures


def audit_futures():
    words = list(product(range(4), repeat=2))
    tested = 0
    for code in range(1 << len(words)):
        if code.bit_count() < len(words)//2:
            continue
        event = [w for i, w in enumerate(words) if (code >> i) & 1]
        assert fixed_futures(event, 2, 2, 2) <= 1
        tested += 1
    # Larger row threshold. Requiring the SAME future would fail at both stages.
    event = [(i, j) for i in range(64) for j in range(64) if (i+j) % 2 == 0]
    assert fixed_futures(event, 2, 32, 2) == 1
    assert fixed_futures(event, 2, 32, 2, coupled=True) == 2
    return tested


def tree(rng, leaves, shape):
    """Generate a full tree with nodes numbered children first."""
    pending = list(range(leaves))
    children = {}
    while len(pending) > 1:
        if shape == 'random':
            i = pending.pop(rng.randrange(len(pending)))
            j = pending.pop(rng.randrange(len(pending)))
        elif shape == 'chain':
            i, j = pending.pop(), pending.pop()
        else:
            i, j = pending.pop(0), pending.pop(0)
        v = leaves + len(children)
        children[v] = (i, j)
        pending.append(v)
    return children, pending[0]


def audit_tree(rng, shape, shuffle, cutoff):
    k, b = 10, 9
    labels = [i for i in range(k) for _ in range(b)]
    head = labels[:shuffle*b]
    rng.shuffle(head)
    labels[:shuffle*b] = head
    # The intervening, pinned switch leaves belong to no data block.
    labels = [x for i in labels for x in (i, None)][:-1]
    children, root = tree(rng, len(labels), shape)
    below = {i: {i} for i in range(len(labels))}
    parent = {}
    for v, (i, j) in children.items():
        below[v] = below[i] | below[j]
        parent[i] = parent[j] = v
    blocks = [{i for i, v in enumerate(labels) if v == j} for j in range(k)]
    paths = {root: {root}}
    for v in reversed(range(root)):
        paths[v] = {v} | paths[parent[v]]
    depth = {v: len(p)-1 for v, p in paths.items()}
    # Build each hull by paths to its highest common ancestor.
    hulls, tops, cuts = [], [], []
    for a in blocks:
        top = max(set.intersection(*(paths[i] for i in a)), key=depth.get)
        tops.append(top)
        hull = {top} | (set.union(*(paths[i] for i in a)) - paths[top])
        hulls.append(hull)
        v = root
        while 3*len(a & below[v]) > 2*b:
            v = max(children[v], key=lambda w: len(a & below[w]))
        assert b <= 3*len(a & below[v]) <= 2*b
        assert v in hull and parent[v] in hull
        cuts.append(v)
    crowded = set()
    for v, u in parent.items():
        split = {i for i, a in enumerate(blocks) if a & below[v] and a - below[v]}
        assert split == {i for i, h in enumerate(hulls) if v in h and u in h}
        if len(split) >= cutoff:
            crowded.add(v)
    remaining = {i for i, h in enumerate(hulls)
                 if not any(v in h and parent[v] in h for v in crowded)}
    assert k - len(remaining) <= 4*cutoff*len(crowded)
    kept = []
    while remaining:
        i = max(remaining, key=lambda j: depth[tops[j]])
        remove = {j for j in remaining if hulls[i] & hulls[j]}
        assert len(remove) <= 2*cutoff
        assert all(tops[i] in hulls[j] for j in remove)
        kept.append(i)
        remaining -= remove
    kept.sort(key=lambda j: -depth[cuts[j]])
    for r, i in enumerate(kept):
        for j in kept[r+1:]:
            assert not (hulls[i] & hulls[j])
            assert not (below[cuts[i]] & blocks[j])
    return len(crowded), len(kept)


if __name__ == '__main__':
    for t in (5, 6):
        bounds(t)
    print("Matching counts and inequalities passed for t = 5, 6")
    print("Good sets checked:", audit_futures(), "plus parity control")
    rng = Random(7319)
    cases = [audit_tree(rng, mode, shuffle, cutoff)
             for mode in ('random', 'balanced', 'chain')
             for shuffle in (0, 5, 10) for cutoff in (2, 4, 7, 11)
             for _ in range(12)]
    print("Tree tests:", len(cases), "with crowded cuts:", sum(q > 0 for q, _ in cases),
          "with crowded cuts and survivors:", sum(bool(q and h) for q, h in cases),
          "max disjoint selections:", max(h for _, h in cases))
    assert any(q and h for q, h in cases)
