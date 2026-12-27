"""Small checks for the separator in ceiling.md, independent of the input.

A cut is between two consecutive points of a fixed spatial order. No
transition rules or values of the target decision are used.
"""
from itertools import combinations, product
from math import comb


def weight(v):
    return (v ^ (v >> 1)).bit_count()


def blocks_at(i, p, lengths):
    for d in lengths:
        p -= d
        yield weight((i >> p) & ((1 << d)-1))


def cover_test(p, lengths, cut_counts):
    assert sum(lengths) <= p and all(d > 0 and d % 2 for d in lengths)
    n = 1 << p
    thresholds = tuple(d//2 for d in lengths)
    vals = [tuple(blocks_at(i, p, lengths)) for i in range(n)]
    keys = [tuple(int(w > h) for w, h in zip(row, thresholds)) for row in vals]
    order = sorted(range(n), key=lambda i: (keys[i], i))
    loc = [0]*n
    for a, i in enumerate(order):
        loc[i] = a
    depth = len(lengths)
    # Every depth-j node is a contiguous interval with this many points.
    for j in range(depth+1):
        size = n >> j
        for t, prefix in enumerate(product((0, 1), repeat=j)):
            group = order[t*size:(t+1)*size]
            assert all(keys[i][:j] == prefix for i in group)
            if j < depth:
                d = lengths[j]
                count = sum(-1 <= vals[i][j]-thresholds[j] <= 2 for i in group)
                assert count == (size >> d) * sum(comb(d, a) for a in range(d+1)
                                                 if -1 <= a-thresholds[j] <= 2)
    # Precompute at each gap the vertices paid for by its active nodes.
    incident = [0]*(n+1)
    first, last = loc.copy(), loc.copy()
    active = [0]*n
    for i in range(n):
        for j in range(i.bit_length()):
            a = i - (1 << j)
            assert all(abs(x-y) <= 2 for x, y in zip(vals[i], vals[a]))
            lo, hi = sorted((loc[a], loc[i]))
            for v in (a, i):
                first[v] = min(first[v], lo)
                last[v] = max(last[v], hi)
    # All intervals of gaps at which v is separated from a neighbour
    # touch its own location. Their union is (first[v], last[v]].
    for v in range(n):
        incident[first[v]+1] ^= 1 << v
        incident[last[v]+1] ^= 1 << v
    for gap in range(1, n+1):
        incident[gap] ^= incident[gap-1]
    assert incident.pop() == 0
    for j in range(depth+1):
        size = n >> j
        for start in range(0, n, size):
            paid = sum(1 << v for v in order[start:start+size]
                       if j == depth or -1 <= vals[v][j]-thresholds[j] <= 2)
            for gap in range(start+1, start+size):
                active[gap] |= paid
    # Single-gap checks imply the union statement for every subset of gaps.
    assert all(not (x & ~y) for x, y in zip(incident, active))
    tried = 0
    for b in cut_counts:
        bound = min(1 << depth, b)*(n >> depth)
        for j, d in enumerate(lengths):
            layer = sum(comb(d, a) for a in range(d+1) if -1 <= a-d//2 <= 2)
            bound += min(1 << j, b)*(n >> (j+d))*layer
        for cuts in combinations(range(1, n), b):
            need = budget = 0
            for gap in cuts:
                need |= incident[gap]
                budget |= active[gap]
            assert not (need & ~budget)
            assert budget.bit_count() <= bound
            tried += 1
    print(p, lengths, n-1, "single gaps,", tried, "selected gap sets")
    return n-1, tried


def carries():
    total = 0
    for d in range(1, 16):
        for i in range(1 << d):
            for j in range(d):
                a = (i + (1 << j)) % (1 << d)
                assert abs(weight(i)-weight(a)) <= 2
                total += 1
    print(total, "digit-block additions including wraparound")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    carries()
    cover_test(4, (1, 1, 1), range(16))
    cover_test(7, (3, 3), (1, 2, 3))
    cover_test(10, (5, 3, 1), (1, 2))
    cover_test(12, (7, 3, 1), (1,))
    cover_test(12, (5, 5, 1), (1,))
    cover_test(12, (11,), (1,))
